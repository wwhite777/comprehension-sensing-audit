"""GRU-D baseline for irregular time series (Task D1.7).

GRU-D (Che et al., 2018) extends GRU with:
  - Learnable decay rates for missing values
  - Time-aware input imputation
  - Masking indicators as additional inputs

For sentence-level features (our case), this simplifies to a standard
encoder with the same output heads as NeuroBelief for fair comparison.
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import Optional


class GRUDBaseline(nn.Module):
    """GRU-D baseline with same output heads as NeuroBelief.

    For sentence-level features, we use a feedforward encoder
    (no temporal sequence yet — matching NeuroBelief's sentence-level mode).
    When we move to word-level sequences, this becomes a true GRU-D.
    """

    def __init__(
        self,
        eeg_input_dim: int = 315,
        gaze_input_dim: int = 6,
        hidden_dim: int = 128,
        latent_dim: int = 64,
        n_cognitive_axes: int = 3,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.latent_dim = latent_dim
        combined_dim = eeg_input_dim + gaze_input_dim + 2  # +2 for modality masks

        # Encoder (replaces GRU-D for sentence-level)
        self.encoder = nn.Sequential(
            nn.Linear(combined_dim, hidden_dim),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, hidden_dim),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, latent_dim),
        )

        # Same output heads as NeuroBelief for fair comparison
        self.cognitive_heads = nn.ModuleList([
            nn.Linear(latent_dim, 1) for _ in range(n_cognitive_axes)
        ])
        self.qa_head = nn.Sequential(
            nn.Linear(latent_dim, 64),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(64, 1),
        )

        # Reconstruction heads
        self.eeg_decoder = nn.Linear(latent_dim, eeg_input_dim)
        self.gaze_decoder = nn.Linear(latent_dim, gaze_input_dim)

    def forward_sentence(
        self,
        eeg_features: torch.Tensor,
        gaze_features: Optional[torch.Tensor] = None,
        eeg_mask: Optional[torch.Tensor] = None,
        gaze_mask: Optional[torch.Tensor] = None,
    ):
        """Forward pass matching NeuroBelief's interface."""
        batch_size = eeg_features.shape[0]
        device = eeg_features.device

        if eeg_mask is None:
            eeg_mask = torch.ones(batch_size, 1, device=device, dtype=torch.bool)
        if gaze_features is None:
            gaze_features = torch.zeros(batch_size, 6, device=device)
        if gaze_mask is None:
            gaze_mask = torch.ones(batch_size, 1, device=device, dtype=torch.bool)

        # Mask-aware input: zero out missing modalities, add mask indicators
        eeg_masked = eeg_features * eeg_mask.float()
        gaze_masked = gaze_features * gaze_mask.float()

        combined = torch.cat([
            eeg_masked,
            gaze_masked,
            eeg_mask.float(),
            gaze_mask.float(),
        ], dim=-1)

        # Encode
        z = self.encoder(combined)

        # Predictions
        cognitive_preds = [head(z).squeeze(-1) for head in self.cognitive_heads]
        qa_logit = self.qa_head(z).squeeze(-1)

        # Reconstruction
        eeg_recon = self.eeg_decoder(z)
        gaze_recon = self.gaze_decoder(z)

        recon_eeg = F.mse_loss(eeg_recon, eeg_features, reduction='mean')
        recon_gaze = torch.tensor(0.0, device=device)
        if gaze_mask.any():
            recon_gaze = F.mse_loss(
                gaze_recon[gaze_mask.squeeze(-1)],
                gaze_features[gaze_mask.squeeze(-1)],
                reduction='mean'
            )

        return {
            'z': z,
            'cognitive_preds': cognitive_preds,
            'qa_logit': qa_logit,
            'recon_eeg': recon_eeg,
            'recon_gaze': recon_gaze,
            'kl': torch.tensor(0.0, device=device),  # no KL for deterministic model
            'betas': torch.tensor([1.0, 1.0]),  # placeholder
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
        """Compute loss — same interface as NeuroBelief."""
        loss = outputs['recon_eeg'] + outputs['recon_gaze']

        label_loss = torch.tensor(0.0, device=outputs['z'].device)
        if workload_label is not None:
            pred = outputs['cognitive_preds'][0]
            valid = ~torch.isnan(workload_label)
            if valid.any():
                label_loss = F.mse_loss(pred[valid], workload_label[valid])
                loss = loss + lambda_label * label_loss

        qa_loss = torch.tensor(0.0, device=outputs['z'].device)
        if qa_label is not None:
            valid_qa = qa_label >= 0
            if valid_qa.any():
                qa_loss = F.binary_cross_entropy_with_logits(
                    outputs['qa_logit'][valid_qa], qa_label[valid_qa],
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
    model = GRUDBaseline(eeg_input_dim=315, gaze_input_dim=6, latent_dim=64)
    print(f"GRU-D params: {sum(p.numel() for p in model.parameters()):,}")

    batch = 8
    eeg = torch.randn(batch, 315)
    gaze = torch.randn(batch, 6)
    workload = torch.randn(batch)
    qa = torch.tensor([1, 0, -1, 1, 0, -1, 1, 0], dtype=torch.float32)

    out = model.forward_sentence(eeg, gaze)
    losses = model.compute_loss(out, workload_label=workload, qa_label=qa)

    print(f"z: {out['z'].shape}")
    print(f"Losses: { {k: v.item() for k, v in losses.items()} }")

    losses['total'].backward()
    print("Backward OK")

# Backward compatibility alias
from neurobelief.models.masked_mlp_baseline import MaskedMLPBaseline as GRUDBaseline

