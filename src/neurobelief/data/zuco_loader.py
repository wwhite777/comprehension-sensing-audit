"""ZuCo 2.0 data loader for NeuroBelief (Tasks D1.2, D1.5).

Reads .mat files (HDF5 format), extracts:
  - Per-sentence raw EEG (105 channels, 500 Hz)
  - Per-sentence band power means (theta, alpha, beta, gamma per channel)
  - Per-word first-fixation-duration EEG epochs
  - Sentence text
  - Comprehension QA labels from answer files

Provides a PyTorch Dataset returning asynchronous event sequences.
"""

import h5py
import numpy as np
import scipy.io as sio
import torch
from torch.utils.data import Dataset
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional
import logging
import json

logger = logging.getLogger(__name__)


def _ensure_feature_vector(x: np.ndarray, target_len: int = 105) -> np.ndarray:
    """Normalize scalar/padded/malformed feature arrays to fixed channel length.

    ZuCo dumps sometimes contain scalar fallbacks for missing rows; this helper
    keeps training inputs shape-stable and records missing-data cases as zeroed
    or broadcasted vectors.
    """
    arr = np.asarray(x).astype(np.float32).reshape(-1)
    if arr.size == target_len:
        return arr
    if arr.size == 0:
        return np.zeros(target_len, dtype=np.float32)
    if arr.size == 1:
        return np.full(target_len, arr.item(), dtype=np.float32)
    if arr.size < target_len:
        out = np.zeros(target_len, dtype=np.float32)
        out[:arr.size] = arr
        return out
    return arr[:target_len]


@dataclass
class ZuCoSentence:
    """One sentence from ZuCo 2.0."""
    subject_id: str
    sentence_idx: int
    task: str                    # "NR" or "TSR"
    text: str
    n_words: int
    raw_eeg: np.ndarray          # (n_samples, 105) raw EEG at 500 Hz
    mean_theta: np.ndarray       # (105,) theta band mean
    mean_alpha: np.ndarray       # (105,) alpha band mean
    mean_beta: np.ndarray        # (105,) beta band mean (if available)
    mean_gamma: np.ndarray       # (105,) gamma band mean (if available)
    qa_correct: Optional[bool]   # True/False/None if no QA for this sentence
    qa_sentence_idx: Optional[int]  # original sentence idx in the answer file


def _deref_string(f: h5py.File, ref) -> str:
    """Dereference a MATLAB string stored as uint16 array."""
    obj = f[ref]
    data = np.array(obj).flatten()
    return ''.join(chr(c) for c in data if c > 0 and c < 65535)


def _deref_array(f: h5py.File, ref) -> np.ndarray:
    """Dereference a MATLAB array."""
    obj = f[ref]
    return np.array(obj)


def load_answers(answer_dir: Path, subject_id: str, task: str = "NR") -> dict:
    """Load comprehension QA answers for a subject.

    Returns dict mapping sentence_idx → bool (correct or not).
    """
    answers = {}
    answer_subdir = answer_dir / subject_id
    if not answer_subdir.exists():
        logger.warning(f"No answer dir for {subject_id}")
        return answers

    for mat_file in sorted(answer_subdir.glob(f"results_{task}_{subject_id}_*.mat")):
        try:
            data = sio.loadmat(str(mat_file))
            if 'answers' in data:
                ans = data['answers']  # (n_questions, 3): [sent_idx, response, correct_answer]
                for row in ans:
                    sent_idx = int(row[0])
                    response = int(row[1])
                    correct = int(row[2])
                    answers[sent_idx] = (response == correct)
        except Exception as e:
            logger.warning(f"Failed to load {mat_file}: {e}")

    return answers


def load_subject_sentences(
    mat_path: Path,
    subject_id: str,
    task: str,
    answer_dir: Optional[Path] = None,
    max_sentences: Optional[int] = None,
) -> list:
    """Load all sentences for one subject from a .mat file.

    Args:
        mat_path: Path to results{Subject}_{Task}.mat
        subject_id: e.g. "YAC"
        task: "NR" or "TSR"
        answer_dir: Path to answers/ directory
        max_sentences: Limit number of sentences (for debugging)

    Returns:
        List of ZuCoSentence objects
    """
    qa_answers = {}
    if answer_dir:
        qa_answers = load_answers(answer_dir, subject_id, task)
        if qa_answers:
            logger.info(f"  Loaded {len(qa_answers)} QA answers for {subject_id}")

    sentences = []
    with h5py.File(str(mat_path), 'r') as f:
        sd = f['sentenceData']
        n_sentences = sd['rawData'].shape[0]

        if max_sentences:
            n_sentences = min(n_sentences, max_sentences)

        for i in range(n_sentences):
            try:
                # Raw EEG
                raw_ref = sd['rawData'][i, 0]
                raw_eeg = np.array(f[raw_ref])  # (n_samples, 105)

                # Sentence text
                content_ref = sd['content'][i, 0]
                text = _deref_string(f, content_ref)

                # Band power means
                mean_theta = np.array(f[sd['mean_t1'][i, 0]]).flatten()
                mean_alpha = np.array(f[sd['mean_a1'][i, 0]]).flatten()

                # Beta and gamma may not always exist
                try:
                    mean_beta = np.array(f[sd['mean_b1'][i, 0]]).flatten()
                except:
                    mean_beta = np.zeros_like(mean_theta)
                try:
                    mean_gamma = np.array(f[sd['mean_g1'][i, 0]]).flatten()
                except:
                    mean_gamma = np.zeros_like(mean_theta)

                # Word count (from word group)
                try:
                    word_ref = sd['word'][i, 0]
                    word_group = f[word_ref]
                    # FFD contains (n_words, 1) references
                    n_words = word_group['FFD'].shape[0]
                except:
                    n_words = len(text.split())

                # QA label
                qa_correct = qa_answers.get(i, None)

                sentences.append(ZuCoSentence(
                    subject_id=subject_id,
                    sentence_idx=i,
                    task=task,
                    text=text,
                    n_words=n_words,
                    raw_eeg=raw_eeg.astype(np.float32),
                    mean_theta=mean_theta.astype(np.float32),
                    mean_alpha=mean_alpha.astype(np.float32),
                    mean_beta=mean_beta.astype(np.float32),
                    mean_gamma=mean_gamma.astype(np.float32),
                    qa_correct=qa_correct,
                    qa_sentence_idx=i if qa_correct is not None else None,
                ))

            except Exception as e:
                logger.warning(f"Failed to load sentence {i} for {subject_id}: {e}")
                continue

    logger.info(f"Loaded {len(sentences)} sentences for {subject_id} ({task})")
    return sentences


def load_all_subjects(
    data_dir: Path,
    answer_dir: Optional[Path] = None,
    task: str = "NR",
    subjects: list = None,
    max_sentences_per_subject: Optional[int] = None,
) -> dict:
    """Load sentences for all subjects.

    Args:
        data_dir: Directory containing results*.mat files
        answer_dir: Directory containing per-subject answer folders
        task: "NR" or "TSR"
        subjects: List of subject IDs. If None, auto-detect from filenames.
        max_sentences_per_subject: Limit for debugging

    Returns:
        dict mapping subject_id → list of ZuCoSentence
    """
    data_dir = Path(data_dir)
    mat_files = sorted(data_dir.glob(f"results*_{task}.mat"))

    if not mat_files:
        raise FileNotFoundError(f"No .mat files found in {data_dir} for task {task}")

    all_data = {}
    for mat_path in mat_files:
        # Extract subject ID from filename: resultsYAC_NR.mat → YAC
        fname = mat_path.stem  # resultsYAC_NR
        subj = fname.replace("results", "").replace(f"_{task}", "")

        if subjects and subj not in subjects:
            continue

        logger.info(f"Loading {subj} from {mat_path.name}...")
        sents = load_subject_sentences(
            mat_path, subj, task,
            answer_dir=answer_dir,
            max_sentences=max_sentences_per_subject,
        )
        all_data[subj] = sents

    logger.info(f"Total: {sum(len(v) for v in all_data.values())} sentences across {len(all_data)} subjects")
    return all_data


def load_preextracted_gaze(feat_dir: Path, subjects: list = None) -> dict:
    """Load pre-extracted sentence-level gaze features from ZuCo benchmark .npy files.

    Features per sentence (9-dim numeric):
      [0] omission_rate, [1] reading_speed, [2] mean_fixation_number,
      [3] mean_fixation_duration, [4] mean_pupil_size, [5] mean_saccade_duration,
      [6] max_saccade_velocity, [7] mean_saccade_amplitude, [8] unknown_gaze_9

    Returns dict mapping (subject_id, sentence_idx) -> np.ndarray (9,)
    """
    feat_dir = Path(feat_dir)
    gaze_map = {}

    for npy_file in sorted(feat_dir.glob("*_sent_gaze_sacc.npy")):
        subj = npy_file.stem.replace("_sent_gaze_sacc", "")
        if subjects and subj not in subjects:
            continue
        data = np.load(npy_file, allow_pickle=True).item()
        for key, vals in data.items():
            # Key format: YAC_NR_0_0 -> subject=YAC, task=NR, sent_idx=0
            parts = key.split("_")
            if len(parts) >= 3:
                task = parts[1]
                try:
                    sent_idx = int(parts[2])
                except ValueError:
                    continue
                numeric = [float(v) for v in vals if not isinstance(v, str)]
                gaze_map[(subj, sent_idx)] = np.array(numeric, dtype=np.float32)

    return gaze_map


class ZuCoDataset(Dataset):
    """PyTorch Dataset for NeuroBelief training.

    Each item returns:
        eeg_features: (315,) sentence-level EEG band power features
        gaze_features: (9,) real gaze features from pre-extracted .npy
        workload_mean: scalar theta/alpha ratio
        qa_correct: 1.0/0.0/-1.0
    """

    def __init__(
        self,
        sentences: list,
        include_subjects: list = None,
        exclude_subjects: list = None,
        gaze_feat_dir: str = None,
    ):
        self.gaze_feat_dir = gaze_feat_dir  # Store for propagation to LOSO splits
        self.sentences = []
        for sent in sentences:
            if include_subjects and sent.subject_id not in include_subjects:
                continue
            if exclude_subjects and sent.subject_id in exclude_subjects:
                continue
            self.sentences.append(sent)

        # Load real gaze features if directory provided
        self.gaze_map = {}
        if gaze_feat_dir:
            subj_ids = list(set(s.subject_id for s in self.sentences))
            self.gaze_map = load_preextracted_gaze(gaze_feat_dir, subj_ids)
            n_matched = sum(1 for s in self.sentences
                          if (s.subject_id, s.sentence_idx) in self.gaze_map)
            logger.info(f"Loaded real gaze features: {n_matched}/{len(self.sentences)} sentences matched")

    def __len__(self):
        return len(self.sentences)

    def __getitem__(self, idx):
        sent = self.sentences[idx]

        mean_theta = _ensure_feature_vector(sent.mean_theta, target_len=105)
        mean_alpha = _ensure_feature_vector(sent.mean_alpha, target_len=105)
        mean_beta = _ensure_feature_vector(sent.mean_beta, target_len=105)
        mean_gamma = _ensure_feature_vector(sent.mean_gamma, target_len=105)

        # EEG features: concatenate band power means
        # theta/alpha ratio for workload
        alpha = mean_alpha.copy()
        alpha[alpha < 1e-10] = 1e-10
        workload = mean_theta / alpha  # (105,)

        workload = np.nan_to_num(workload, nan=0.0, posinf=0.0, neginf=0.0)
        mean_theta = np.nan_to_num(mean_theta, nan=0.0, posinf=0.0, neginf=0.0)
        mean_alpha = np.nan_to_num(mean_alpha, nan=0.0, posinf=0.0, neginf=0.0)
        mean_beta = np.nan_to_num(mean_beta, nan=0.0, posinf=0.0, neginf=0.0)
        mean_gamma = np.nan_to_num(mean_gamma, nan=0.0, posinf=0.0, neginf=0.0)

        eeg_features = np.concatenate([
            mean_theta,        # (105,)
            mean_alpha,        # (105,)
            workload,          # (105,)
        ])  # (315,)

        # QA label
        qa = 1.0 if sent.qa_correct is True else (0.0 if sent.qa_correct is False else -1.0)

        # Real gaze features (9-dim) or zeros if not available
        gaze_key = (sent.subject_id, sent.sentence_idx)
        if gaze_key in self.gaze_map:
            gaze_raw = self.gaze_map[gaze_key]
            gaze_features = np.nan_to_num(gaze_raw, nan=0.0, posinf=0.0, neginf=0.0)
            gaze_available = True
        else:
            gaze_features = np.zeros(9, dtype=np.float32)
            gaze_available = False

        return {
            'eeg_features': torch.tensor(eeg_features, dtype=torch.float32),
            'gaze_features': torch.tensor(gaze_features, dtype=torch.float32),
            'gaze_available': torch.tensor(gaze_available, dtype=torch.bool),
            'workload_mean': torch.tensor(np.mean(workload), dtype=torch.float32),
            'subject_id': sent.subject_id,
            'sentence_idx': sent.sentence_idx,
            'qa_correct': torch.tensor(qa, dtype=torch.float32),
            'text': sent.text,
            'n_words': sent.n_words,
        }

    def get_subject_ids(self) -> list:
        return sorted(set(s.subject_id for s in self.sentences))

    def get_loso_splits(self):
        """Generate leave-one-subject-out splits.

        Yields (train_dataset, test_dataset, held_out_subject) tuples.
        Propagates gaze_feat_dir so child datasets load real gaze features.
        """
        subjects = self.get_subject_ids()
        for held_out in subjects:
            train = ZuCoDataset(self.sentences, exclude_subjects=[held_out],
                                gaze_feat_dir=self.gaze_feat_dir)
            test = ZuCoDataset(self.sentences, include_subjects=[held_out],
                               gaze_feat_dir=self.gaze_feat_dir)
            yield train, test, held_out
