"""KL annealing and fixed expert weights used by the ZuCo neural configurations."""
import torch

from neurobelief.models.neurobelief import NeuroBelief
from neurobelief.training.trainer import Trainer

ANNEAL_EPOCHS = 10


class KLAnnealTrainer(Trainer):
    """lambda_kl = min(1, epoch/ANNEAL_EPOCHS) for training; eval at 1.0."""

    def train_epoch(self, loader):
        e = getattr(self, '_epoch_counter', 0)
        self.cfg.lambda_kl = min(1.0, e / ANNEAL_EPOCHS)
        self._epoch_counter = e + 1
        return super().train_epoch(loader)

    def evaluate(self, loader):
        saved = self.cfg.lambda_kl
        self.cfg.lambda_kl = 1.0
        try:
            return super().evaluate(loader)
        finally:
            self.cfg.lambda_kl = saved


class VanillaPoENeuroBelief(NeuroBelief):
    """Fixed unit expert weights (beta -> 1.0), matching the frozen vanilla runs."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with torch.no_grad():
            self.poe.beta_logits.fill_(10.0)
        self.poe.beta_logits.requires_grad = False
