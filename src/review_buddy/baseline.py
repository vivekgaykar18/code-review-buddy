"""Simple baselines that do not look at the held-out families while being designed.

The rules below were written from the category definitions, before the test
score was computed, and they are not tuned on the test set.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from review_buddy.features import structural_features


def majority_labels(train_labels: pd.Series, n_rows: int) -> np.ndarray:
    mode = pd.Series(train_labels).mode().iloc[0]
    return np.array([mode] * n_rows)


def rule_label(code: str) -> str:
    facts = structural_features(code)
    if facts["parses"] < 0.5:
        return "syntax"
    if facts["camel_case_ratio"] >= 0.4:
        return "naming"
    if facts["mean_ident_len"] <= 2.5 and facts["short_ident_ratio"] >= 0.6:
        return "naming"
    if (
        facts["max_nesting"] >= 6
        or facts["max_line_len"] >= 100
        or facts["n_magic_numbers"] >= 6
    ):
        return "readability"
    return "clean"


def rule_labels(codes) -> np.ndarray:
    return np.array([rule_label(code) for code in codes])
