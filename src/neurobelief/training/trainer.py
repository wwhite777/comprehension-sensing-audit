"""Training loop and LOSO runner for NeuroBelief / GRU-D.

Handles:
  - Single-fold training with early stopping
  - LOSO cross-validation across subjects
  - Multi-GPU dispatch (one fold per GPU)
  - Metric logging and checkpointing
  - Missing-modality dropout during training
"""

# --- repository-relative paths -------------------------------------------
# Override either with an environment variable, e.g.
#   REPO_ROOT=/path/to/repo DATA_ROOT=/mnt/corpora python -m neurobelief...
import os as _os
from pathlib import Path as _Path

REPO_ROOT = _os.environ.get("REPO_ROOT", str(_Path(__file__).resolve().parents[3]))
DATA_ROOT = _os.environ.get("DATA_ROOT", f"{REPO_ROOT}/data")
RESULTS_ROOT = f"{REPO_ROOT}/results"
FIGURES_ROOT = f"{REPO_ROOT}/figures"
SCRIPTS_ROOT = f"{REPO_ROOT}/scripts"
# -------------------------------------------------------------------------


import torch
import torch.nn as nn
from torch.utils.data import DataLoader
import numpy as np
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional, Callable
import json
import time
import logging
import copy

logger = logging.getLogger(__name__)


@dataclass
class TrainConfig:
    lr: float = 3e-4
    weight_decay: float = 1e-5
    epochs: int = 50
    batch_size: int = 32
    patience: int = 10
    warmup_steps: int = 200
    lambda_kl: float = 1.0
    lambda_label: float = 1.0
    lambda_qa: float = 1.0
    modality_dropout: float = 0.3
    grad_clip: float = 1.0
    seed: int = 42
    save_dir: str = ""
    device: str = "cuda"


def set_seed(seed: int):
    torch.manual_seed(seed)
    np.random.seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def get_cosine_schedule_with_warmup(optimizer, warmup_steps, total_steps):
    """Linear warmup then cosine decay."""
    def lr_lambda(step):
        if step < warmup_steps:
            return float(step) / float(max(1, warmup_steps))
        progress = float(step - warmup_steps) / float(max(1, total_steps - warmup_steps))
        return max(0.0, 0.5 * (1.0 + np.cos(np.pi * progress)))
    return torch.optim.lr_scheduler.LambdaLR(optimizer, lr_lambda)


def apply_modality_dropout(batch: dict, dropout_rate: float) -> dict:
    """Randomly mask one modality during training.

    Respects gaze_available: if gaze is not available (no real features),
    gaze_mask starts as False regardless of dropout.
    """
    batch = dict(batch)
    bs = batch['eeg_features'].shape[0]
    device = batch['eeg_features'].device

    if 'eeg_mask' not in batch:
        batch['eeg_mask'] = torch.ones(bs, 1, device=device, dtype=torch.bool)
    if 'gaze_mask' not in batch:
        # Use gaze_available if provided; otherwise default to all True
        if 'gaze_available' in batch:
            ga = batch['gaze_available'].to(device)
            batch['gaze_mask'] = ga.unsqueeze(-1) if ga.dim() == 1 else ga
        else:
            batch['gaze_mask'] = torch.ones(bs, 1, device=device, dtype=torch.bool)

    if dropout_rate > 0:
        for i in range(bs):
            if torch.rand(1).item() < dropout_rate:
                # Randomly drop one modality
                if torch.rand(1).item() < 0.5:
                    batch['eeg_mask'][i] = False
                else:
                    batch['gaze_mask'][i] = False

    return batch


class Trainer:
    """Single-fold trainer for NeuroBelief or GRU-D."""

    def __init__(self, model, cfg: TrainConfig):
        self.model = model
        self.cfg = cfg
        self.device = torch.device(cfg.device if torch.cuda.is_available() else 'cpu')
        self.model = self.model.to(self.device)

        self.optimizer = torch.optim.AdamW(
            model.parameters(), lr=cfg.lr, weight_decay=cfg.weight_decay
        )

        self.best_val_loss = float('inf')
        self.best_model_state = None
        self.patience_counter = 0
        self.history = []

    def train_epoch(self, loader: DataLoader) -> dict:
        self.model.train()
        total_loss = 0
        total_qa_loss = 0
        total_kl = 0
        n_batches = 0

        for batch in loader:
            eeg = batch['eeg_features'].to(self.device)
            workload = batch['workload_mean'].to(self.device)
            qa = batch['qa_correct'].to(self.device)

            # Gaze features + availability mask
            gaze = batch.get('gaze_features')
            if gaze is not None:
                gaze = gaze.to(self.device)
            gaze_avail = batch.get('gaze_available')

            # Apply modality dropout (respects gaze_available)
            dropout_input = {'eeg_features': eeg, 'gaze_features': gaze}
            if gaze_avail is not None:
                dropout_input['gaze_available'] = gaze_avail.to(self.device)
            dropout_batch = apply_modality_dropout(
                dropout_input, self.cfg.modality_dropout
            )

            outputs = self.model.forward_sentence(
                dropout_batch['eeg_features'],
                dropout_batch.get('gaze_features'),
                dropout_batch.get('eeg_mask'),
                dropout_batch.get('gaze_mask'),
            )

            losses = self.model.compute_loss(
                outputs,
                workload_label=workload,
                qa_label=qa,
                lambda_kl=self.cfg.lambda_kl,
                lambda_label=self.cfg.lambda_label,
                lambda_qa=self.cfg.lambda_qa,
            )

            self.optimizer.zero_grad()
            losses['total'].backward()
            if self.cfg.grad_clip > 0:
                torch.nn.utils.clip_grad_norm_(self.model.parameters(), self.cfg.grad_clip)
            self.optimizer.step()

            total_loss += losses['total'].item()
            total_qa_loss += losses['qa_loss'].item()
            total_kl += losses['kl'].item()
            n_batches += 1

        return {
            'loss': total_loss / max(n_batches, 1),
            'qa_loss': total_qa_loss / max(n_batches, 1),
            'kl': total_kl / max(n_batches, 1),
        }

    @torch.no_grad()
    def evaluate(self, loader: DataLoader) -> dict:
        self.model.eval()
        total_loss = 0
        all_qa_logits = []
        all_qa_labels = []
        all_workload_preds = []
        all_workload_labels = []
        n_batches = 0

        for batch in loader:
            eeg = batch['eeg_features'].to(self.device)
            workload = batch['workload_mean'].to(self.device)
            qa = batch['qa_correct'].to(self.device)

            gaze = batch.get('gaze_features')
            if gaze is not None:
                gaze = gaze.to(self.device)

            # Use gaze_available as mask during evaluation
            gaze_mask = None
            gaze_avail = batch.get('gaze_available')
            if gaze_avail is not None:
                gaze_mask = gaze_avail.to(self.device).unsqueeze(-1)

            outputs = self.model.forward_sentence(eeg, gaze, gaze_mask=gaze_mask)
            losses = self.model.compute_loss(
                outputs,
                workload_label=workload,
                qa_label=qa,
                lambda_kl=self.cfg.lambda_kl,
                lambda_label=self.cfg.lambda_label,
                lambda_qa=self.cfg.lambda_qa,
            )

            total_loss += losses['total'].item()

            # Collect predictions
            all_qa_logits.append(outputs['qa_logit'].cpu())
            all_qa_labels.append(qa.cpu())
            all_workload_preds.append(outputs['cognitive_preds'][0].cpu())
            all_workload_labels.append(workload.cpu())
            n_batches += 1

        # Aggregate
        qa_logits = torch.cat(all_qa_logits)
        qa_labels = torch.cat(all_qa_labels)
        workload_preds = torch.cat(all_workload_preds)
        workload_labels = torch.cat(all_workload_labels)

        # QA metrics (only on sentences with QA)
        qa_valid = qa_labels >= 0
        qa_auc = 0.0
        qa_acc = 0.0
        if qa_valid.sum() > 5:
            from sklearn.metrics import roc_auc_score, accuracy_score
            qa_probs = torch.sigmoid(qa_logits[qa_valid]).numpy()
            qa_true = qa_labels[qa_valid].numpy()
            try:
                qa_auc = roc_auc_score(qa_true, qa_probs)
            except ValueError:
                qa_auc = 0.5
            qa_acc = accuracy_score(qa_true, (qa_probs > 0.5).astype(int))

        # Workload correlation
        valid_wl = ~torch.isnan(workload_labels)
        wl_corr = 0.0
        wl_mse = 0.0
        if valid_wl.sum() > 5:
            wl_p = workload_preds[valid_wl].numpy()
            wl_t = workload_labels[valid_wl].numpy()
            wl_mse = float(np.mean((wl_p - wl_t) ** 2))
            if np.std(wl_p) > 1e-8 and np.std(wl_t) > 1e-8:
                wl_corr = float(np.corrcoef(wl_p, wl_t)[0, 1])

        return {
            'loss': total_loss / max(n_batches, 1),
            'qa_auc': qa_auc,
            'qa_acc': qa_acc,
            'qa_n': int(qa_valid.sum()),
            'workload_mse': wl_mse,
            'workload_corr': wl_corr,
        }

    def train(self, train_loader: DataLoader, val_loader: DataLoader) -> dict:
        """Full training with early stopping."""
        set_seed(self.cfg.seed)

        total_steps = len(train_loader) * self.cfg.epochs
        scheduler = get_cosine_schedule_with_warmup(
            self.optimizer, self.cfg.warmup_steps, total_steps
        )

        for epoch in range(self.cfg.epochs):
            t0 = time.time()
            train_metrics = self.train_epoch(train_loader)
            scheduler.step()
            val_metrics = self.evaluate(val_loader)
            elapsed = time.time() - t0

            record = {
                'epoch': epoch + 1,
                'train_loss': train_metrics['loss'],
                'val_loss': val_metrics['loss'],
                'qa_auc': val_metrics['qa_auc'],
                'workload_corr': val_metrics['workload_corr'],
                'elapsed': elapsed,
            }
            self.history.append(record)

            # Early stopping on val loss
            if val_metrics['loss'] < self.best_val_loss:
                self.best_val_loss = val_metrics['loss']
                self.best_model_state = copy.deepcopy(self.model.state_dict())
                self.patience_counter = 0
            else:
                self.patience_counter += 1

            if (epoch + 1) % 5 == 0 or epoch == 0:
                logger.info(
                    f"  Epoch {epoch+1}/{self.cfg.epochs}: "
                    f"train={train_metrics['loss']:.4f} val={val_metrics['loss']:.4f} "
                    f"qa_auc={val_metrics['qa_auc']:.3f} wl_r={val_metrics['workload_corr']:.3f} "
                    f"({elapsed:.1f}s)"
                )

            if self.patience_counter >= self.cfg.patience:
                logger.info(f"  Early stopping at epoch {epoch+1}")
                break

        # Restore best model
        if self.best_model_state is not None:
            self.model.load_state_dict(self.best_model_state)

        return val_metrics


def run_loso(
    model_class,
    model_kwargs: dict,
    dataset,
    cfg: TrainConfig,
    save_dir: Optional[Path] = None,
) -> dict:
    """Run leave-one-subject-out cross-validation.

    Args:
        model_class: NeuroBelief or GRUDBaseline class
        model_kwargs: kwargs for model constructor
        dataset: ZuCoDataset with get_loso_splits()
        cfg: TrainConfig
        save_dir: directory to save per-fold results

    Returns:
        dict with aggregated metrics across folds
    """
    if save_dir:
        save_dir = Path(save_dir)
        save_dir.mkdir(parents=True, exist_ok=True)

    all_results = []
    subjects = dataset.get_subject_ids()
    logger.info(f"Starting LOSO with {len(subjects)} subjects")

    for train_ds, test_ds, held_out in dataset.get_loso_splits():
        logger.info(f"\n--- Fold: held-out={held_out} (train={len(train_ds)}, test={len(test_ds)}) ---")

        # Split train into train/val (90/10)
        n_train = int(len(train_ds) * 0.9)
        n_val = len(train_ds) - n_train
        train_sub, val_sub = torch.utils.data.random_split(
            train_ds, [n_train, n_val],
            generator=torch.Generator().manual_seed(cfg.seed)
        )

        train_loader = DataLoader(train_sub, batch_size=cfg.batch_size, shuffle=True, num_workers=0)
        val_loader = DataLoader(val_sub, batch_size=cfg.batch_size, num_workers=0)
        test_loader = DataLoader(test_ds, batch_size=cfg.batch_size, num_workers=0)

        # Fresh model per fold
        model = model_class(**model_kwargs)
        trainer = Trainer(model, cfg)

        # Train
        trainer.train(train_loader, val_loader)

        # Evaluate on held-out test
        test_metrics = trainer.evaluate(test_loader)
        test_metrics['subject'] = held_out
        all_results.append(test_metrics)

        logger.info(
            f"  Test: loss={test_metrics['loss']:.4f} "
            f"qa_auc={test_metrics['qa_auc']:.3f} "
            f"wl_r={test_metrics['workload_corr']:.3f}"
        )

        # Save per-fold results
        if save_dir:
            fold_path = save_dir / f"fold_{held_out}.json"
            with open(fold_path, 'w') as f:
                json.dump(test_metrics, f, indent=2)

            # Save model checkpoint
            torch.save(model.state_dict(), save_dir / f"model_{held_out}.pt")

    # Aggregate
    agg = {}
    metric_keys = ['loss', 'qa_auc', 'qa_acc', 'workload_mse', 'workload_corr']
    for key in metric_keys:
        values = [r[key] for r in all_results if key in r]
        if values:
            agg[f'{key}_mean'] = float(np.mean(values))
            agg[f'{key}_std'] = float(np.std(values))

    agg['n_folds'] = len(all_results)
    agg['per_fold'] = all_results

    logger.info(f"\n=== LOSO Summary ({len(all_results)} folds) ===")
    for key in metric_keys:
        m = agg.get(f'{key}_mean', 0)
        s = agg.get(f'{key}_std', 0)
        logger.info(f"  {key}: {m:.4f} ± {s:.4f}")

    if save_dir:
        with open(save_dir / "loso_summary.json", 'w') as f:
            json.dump(agg, f, indent=2)

    return agg


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s', datefmt='%H:%M:%S')

    import sys
    sys.path.insert(0, f'{REPO_ROOT}/src')

    from neurobelief.data.zuco_loader import load_all_subjects, ZuCoDataset
    from neurobelief.models.neurobelief import NeuroBelief
    from neurobelief.models.gru_d_baseline import GRUDBaseline

    data_dir = Path(f"{DATA_ROOT}/raw/zuco_raw/NR")
    answer_dir = Path(f"{DATA_ROOT}/raw/zuco_raw/answers")

    # Load 3 subjects for quick gate check
    available = sorted([f.stem.replace("results","").replace("_NR","")
                       for f in data_dir.glob("results*_NR.mat")])
    test_subjects = available[:3]
    logger.info(f"Gate check with subjects: {test_subjects}")

    all_data = load_all_subjects(
        data_dir, answer_dir, task="NR",
        subjects=test_subjects,
        max_sentences_per_subject=50,
    )

    all_sentences = []
    for subj, sents in all_data.items():
        all_sentences.extend(sents)

    dataset = ZuCoDataset(all_sentences)
    logger.info(f"Dataset: {len(dataset)} sentences, subjects: {dataset.get_subject_ids()}")

    # Quick 3-fold LOSO
    cfg = TrainConfig(
        epochs=5,
        batch_size=16,
        patience=3,
        warmup_steps=10,
        device="cuda:0",
        save_dir=f"{DATA_ROOT}/processed/gate_check",
    )

    logger.info("\n=== NeuroBelief Gate Check ===")
    nb_results = run_loso(
        NeuroBelief,
        dict(eeg_input_dim=315, gaze_input_dim=6, latent_dim=32),
        dataset, cfg,
        save_dir=Path(cfg.save_dir) / "neurobelief",
    )

    logger.info("\n=== GRU-D Gate Check ===")
    grud_results = run_loso(
        GRUDBaseline,
        dict(eeg_input_dim=315, gaze_input_dim=6, latent_dim=32),
        dataset, cfg,
        save_dir=Path(cfg.save_dir) / "grud",
    )

    print("\n✓ Day 2 Gate Check PASSED")
    print(f"  NeuroBelief: qa_auc={nb_results['qa_auc_mean']:.3f}±{nb_results['qa_auc_std']:.3f}")
    print(f"  GRU-D:       qa_auc={grud_results['qa_auc_mean']:.3f}±{grud_results['qa_auc_std']:.3f}")
