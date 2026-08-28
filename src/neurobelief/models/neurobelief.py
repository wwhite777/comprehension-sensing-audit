"""NeuroBelief: Neural CDE + Tempered PoE model (Tasks D1.6, D1.8).

Architecture:
  (A) Modality-specific encoders (EEG MLP, Gaze MLP)
  (B) Neural CDE latent core: dz = f_θ(z) · dX
  (C) Tempered Product-of-Experts posterior fusion
  (D) Projection heads for cognitive axes + QA prediction
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import torchcde
import math
from typing import Optional


class MLPEncoder(nn.Module):
    """Simple MLP encoder for one modality."""

    def __init__(self, input_dim: int, hidden_dim: int, output_dim: int):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, output_dim),
        )

    def forward(self, x):
        return self.net(x)


class CDEFunc(nn.Module):
    """Neural CDE vector field: f_θ(z) mapping z → (latent_dim × input_dim) matrix.

    dz_t = f_θ(z_t) · dX_t
    """

    def __init__(self, latent_dim: int, input_dim: int, hidden_dim: int = 128):
        super().__init__()
        self.latent_dim = latent_dim
        self.input_dim = input_dim

        self.net = nn.Sequential(
            nn.Linear(latent_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, latent_dim * input_dim),
        )

    def forward(self, t, z):
        # z: (batch, latent_dim)
        out = self.net(z)  # (batch, latent_dim * input_dim)
        return out.view(-1, self.latent_dim, self.input_dim)


class TemperedPoE(nn.Module):
    """Tempered Product-of-Experts posterior fusion.

    q(z|·) ∝ p(z|prior) · [q_E(z|x_E)]^β_E · [q_G(z|x_G)]^β_G

    For diagonal Gaussians, this is closed-form:
      Σ^{-1} = Σ_prior^{-1} + β_E·Σ_E^{-1}·mask_E + β_G·Σ_G^{-1}·mask_G
      μ = Σ · (Σ_prior^{-1}·μ_prior + β_E·Σ_E^{-1}·μ_E·mask_E + ...)
    """

    def __init__(self, latent_dim: int, n_experts: int = 2, init_beta: float = 0.8):
        super().__init__()
        self.latent_dim = latent_dim
        # Learnable temperature per expert (logit-space, sigmoid to [0,1])
        self.beta_logits = nn.Parameter(torch.full((n_experts,), math.log(init_beta / (1 - init_beta))))

    @property
    def betas(self):
        """Current temperature values in [0.1, 1.0] (floored at 0.1 to prevent collapse)."""
        raw = torch.sigmoid(self.beta_logits)
        return 0.1 + 0.9 * raw  # map to [0.1, 1.0]

    def forward(
        self,
        prior_mu: torch.Tensor,       # (batch, d)
        prior_logvar: torch.Tensor,    # (batch, d)
        expert_mus: list,              # list of (batch, d) tensors
        expert_logvars: list,          # list of (batch, d) tensors
        expert_masks: list,            # list of (batch, 1) bool masks
    ):
        """Compute tempered PoE posterior.

        Returns:
            mu: (batch, d) posterior mean
            logvar: (batch, d) posterior log-variance
        """
        betas = self.betas  # (n_experts,)

        # Prior precision (clamped for numerical stability)
        prior_logvar_clamped = prior_logvar.clamp(-20, 20)
        prior_precision = torch.exp(-prior_logvar_clamped)  # (batch, d)
        precision = prior_precision.clone()
        weighted_mu = prior_precision * prior_mu

        for i, (e_mu, e_logvar, mask) in enumerate(zip(expert_mus, expert_logvars, expert_masks)):
            # Clamp logvar to prevent inf precision (which causes NaN via inf*0)
            e_logvar_clamped = e_logvar.clamp(-20, 20)
            e_precision = torch.exp(-e_logvar_clamped)  # (batch, d)
            beta_i = betas[i]
            mask_f = mask.float()  # (batch, 1)

            precision = precision + beta_i * e_precision * mask_f
            weighted_mu = weighted_mu + beta_i * e_precision * e_mu * mask_f

        logvar = -torch.log(precision + 1e-8)
        mu = weighted_mu / (precision + 1e-8)

        return mu, logvar


class NeuroBelief(nn.Module):
    """Full NeuroBelief model.

    Input: sequence of (eeg_features, gaze_features, timestamps) events
    Output: latent state z_t, cognitive axis projections, QA prediction
    """

    def __init__(
        self,
        eeg_input_dim: int = 315,     # 3 × 105 channels (theta, alpha, workload)
        gaze_input_dim: int = 6,       # fixation features
        encoder_hidden_dim: int = 128,
        encoder_output_dim: int = 64,  # embedding dim per modality
        latent_dim: int = 64,
        cde_hidden_dim: int = 128,
        n_cognitive_axes: int = 3,     # workload, struggle, confusion
        dropout: float = 0.1,
    ):
        super().__init__()
        self.latent_dim = latent_dim
        self.encoder_output_dim = encoder_output_dim

        # (A) Modality encoders
        self.eeg_encoder = MLPEncoder(eeg_input_dim, encoder_hidden_dim, encoder_output_dim)
        self.gaze_encoder = MLPEncoder(gaze_input_dim, encoder_hidden_dim, encoder_output_dim)

        # Combined input dim for CDE control path: encoder_output + 1 (time)
        cde_input_dim = encoder_output_dim + 1

        # (B) Neural CDE
        self.cde_func = CDEFunc(latent_dim, cde_input_dim, cde_hidden_dim)
        self.z0_net = nn.Linear(encoder_output_dim, latent_dim * 2)  # initial z0 from first observation

        # (C) Tempered PoE
        # Per-modality inference networks: x → (mu, logvar)
        self.eeg_inference = nn.Sequential(
            nn.Linear(encoder_output_dim, latent_dim * 2),
        )
        self.gaze_inference = nn.Sequential(
            nn.Linear(encoder_output_dim, latent_dim * 2),
        )
        self.poe = TemperedPoE(latent_dim, n_experts=2)

        # Prior network: z_prev → (mu_prior, logvar_prior)
        self.prior_net = nn.Sequential(
            nn.Linear(latent_dim, 128),
            nn.GELU(),
            nn.Linear(128, latent_dim * 2),
        )

        # (D) Projection heads
        self.cognitive_heads = nn.ModuleList([
            nn.Linear(latent_dim, 1) for _ in range(n_cognitive_axes)
        ])
        self.qa_head = nn.Sequential(
            nn.Linear(latent_dim, 64),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(64, 1),
        )

        # Reconstruction heads (for ELBO)
        self.eeg_decoder = nn.Linear(latent_dim, eeg_input_dim)
        self.gaze_decoder = nn.Linear(latent_dim, gaze_input_dim)

    def encode_initial(self, first_obs: torch.Tensor) -> tuple:
        """Compute initial latent state from first observation."""
        h = self.z0_net(first_obs)
        mu, logvar = h.chunk(2, dim=-1)
        return mu, logvar

    def get_expert_params(self, eeg_emb: torch.Tensor, gaze_emb: torch.Tensor):
        """Get per-modality posterior parameters."""
        eeg_h = self.eeg_inference(eeg_emb)
        eeg_mu, eeg_logvar = eeg_h.chunk(2, dim=-1)

        gaze_h = self.gaze_inference(gaze_emb)
        gaze_mu, gaze_logvar = gaze_h.chunk(2, dim=-1)

        return (eeg_mu, eeg_logvar), (gaze_mu, gaze_logvar)

    def reparameterize(self, mu: torch.Tensor, logvar: torch.Tensor) -> torch.Tensor:
        """Sample z from q(z|x) using reparameterization trick."""
        std = torch.exp(0.5 * logvar)
        eps = torch.randn_like(std)
        return mu + eps * std

    def forward_sentence(
        self,
        eeg_features: torch.Tensor,     # (batch, eeg_input_dim)
        gaze_features: Optional[torch.Tensor] = None,  # (batch, gaze_input_dim) or None
        eeg_mask: Optional[torch.Tensor] = None,   # (batch, 1) bool
        gaze_mask: Optional[torch.Tensor] = None,   # (batch, 1) bool
    ):
        """Forward pass for sentence-level features.

        This is the simplified version for pre-extracted features.
        For the full Neural CDE version, use forward_sequence().

        Returns dict with z, predictions, and loss components.
        """
        batch_size = eeg_features.shape[0]
        device = eeg_features.device

        if eeg_mask is None:
            eeg_mask = torch.ones(batch_size, 1, device=device, dtype=torch.bool)
        if gaze_mask is None and gaze_features is not None:
            gaze_mask = torch.ones(batch_size, 1, device=device, dtype=torch.bool)
        elif gaze_mask is None:
            gaze_mask = torch.zeros(batch_size, 1, device=device, dtype=torch.bool)

        # Encode
        eeg_emb = self.eeg_encoder(eeg_features)  # (batch, encoder_output_dim)

        if gaze_features is not None and gaze_mask.any():
            gaze_emb = self.gaze_encoder(gaze_features)
        else:
            gaze_emb = torch.zeros(batch_size, self.encoder_output_dim, device=device)
            gaze_mask = torch.zeros(batch_size, 1, device=device, dtype=torch.bool)

        # Initial state / prior
        prior_params = self.prior_net(torch.zeros(batch_size, self.latent_dim, device=device))
        prior_mu, prior_logvar = prior_params.chunk(2, dim=-1)

        # Expert posteriors
        (eeg_mu, eeg_logvar), (gaze_mu, gaze_logvar) = self.get_expert_params(eeg_emb, gaze_emb)

        # Tempered PoE fusion
        post_mu, post_logvar = self.poe(
            prior_mu, prior_logvar,
            [eeg_mu, gaze_mu],
            [eeg_logvar, gaze_logvar],
            [eeg_mask, gaze_mask],
        )

        # Sample z
        z = self.reparameterize(post_mu, post_logvar)

        # Projection heads
        cognitive_preds = [head(z).squeeze(-1) for head in self.cognitive_heads]
        qa_logit = self.qa_head(z).squeeze(-1)

        # Reconstruction
        eeg_recon = self.eeg_decoder(z)
        gaze_recon = self.gaze_decoder(z)

        # KL divergence (free bits with floor 0.1 nats/dim)
        # Clamp logvars for numerical stability
        prior_lv = prior_logvar.clamp(-20, 20)
        post_lv = post_logvar.clamp(-20, 20)
        kl_per_dim = 0.5 * (
            prior_lv - post_lv
            + (torch.exp(post_lv) + (post_mu - prior_mu) ** 2) / (torch.exp(prior_lv) + 1e-8)
            - 1
        )
        free_bits = 0.1
        kl_per_dim = torch.clamp(kl_per_dim, min=free_bits)
        kl = kl_per_dim.sum(dim=-1).mean()

        # Reconstruction loss
        recon_eeg = F.mse_loss(eeg_recon, eeg_features, reduction='mean')
        recon_gaze = 0.0
        if gaze_features is not None and gaze_mask.any():
            recon_gaze = F.mse_loss(
                gaze_recon[gaze_mask.squeeze(-1)],
                gaze_features[gaze_mask.squeeze(-1)],
                reduction='mean'
            )

        return {
            'z': z,
            'post_mu': post_mu,
            'post_logvar': post_logvar,
            'cognitive_preds': cognitive_preds,
            'qa_logit': qa_logit,
            'kl': kl,
            'recon_eeg': recon_eeg,
            'recon_gaze': recon_gaze,
            'betas': self.poe.betas.detach(),
        }

    def compute_loss(
        self,
        outputs: dict,
        workload_label: Optional[torch.Tensor] = None,
        qa_label: Optional[torch.Tensor] = None,
        lambda_kl: float = 1.0,
        lambda_label: float = 1.0,
        lambda_qa: float = 1.0,
    ) -> dict:
        """Compute total training loss.

        L = recon_eeg + recon_gaze + λ_kl·KL + λ_label·L_label + λ_qa·L_qa
        """
        loss = outputs['recon_eeg'] + outputs['recon_gaze'] + lambda_kl * outputs['kl']

        # Supervised workload loss
        label_loss = torch.tensor(0.0, device=outputs['z'].device)
        if workload_label is not None:
            pred_workload = outputs['cognitive_preds'][0]  # first head = workload
            valid = ~torch.isnan(workload_label)
            if valid.any():
                label_loss = F.mse_loss(pred_workload[valid], workload_label[valid])
                loss = loss + lambda_label * label_loss

        # QA prediction loss (binary cross-entropy)
        qa_loss = torch.tensor(0.0, device=outputs['z'].device)
        if qa_label is not None:
            valid_qa = qa_label >= 0  # -1 means no QA for this sentence
            if valid_qa.any():
                qa_loss = F.binary_cross_entropy_with_logits(
                    outputs['qa_logit'][valid_qa],
                    qa_label[valid_qa],
                )
                loss = loss + lambda_qa * qa_loss

        return {
            'total': loss,
            'recon_eeg': outputs['recon_eeg'],
            'recon_gaze': outputs['recon_gaze'],
            'kl': outputs['kl'],
            'label_loss': label_loss,
            'qa_loss': qa_loss,
        }


if __name__ == "__main__":
    # Quick shape test
    model = NeuroBelief(eeg_input_dim=315, gaze_input_dim=6, latent_dim=64)
    print(f"Total params: {sum(p.numel() for p in model.parameters()):,}")
    print(f"Trainable params: {sum(p.numel() for p in model.parameters() if p.requires_grad):,}")

    # Test forward pass
    batch = 8
    eeg = torch.randn(batch, 315)
    gaze = torch.randn(batch, 6)
    workload = torch.randn(batch)
    qa = torch.tensor([1, 0, -1, 1, 0, -1, 1, 0], dtype=torch.float32)

    out = model.forward_sentence(eeg, gaze)
    losses = model.compute_loss(out, workload_label=workload, qa_label=qa)

    print(f"\nz: {out['z'].shape}")
    print(f"cognitive_preds: {[p.shape for p in out['cognitive_preds']]}")
    print(f"qa_logit: {out['qa_logit'].shape}")
    print(f"betas: {out['betas']}")
    print(f"\nLosses:")
    for k, v in losses.items():
        print(f"  {k}: {v.item():.4f}")

    # Test backward
    losses['total'].backward()
    print("\nBackward pass OK")

    # Test missing modality
    out_eeg_only = model.forward_sentence(
        eeg, gaze,
        eeg_mask=torch.ones(batch, 1, dtype=torch.bool),
        gaze_mask=torch.zeros(batch, 1, dtype=torch.bool),
    )
    print(f"\nEEG-only z: {out_eeg_only['z'].shape}")
    print(f"EEG-only betas: {out_eeg_only['betas']}")
