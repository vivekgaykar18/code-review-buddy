"""Hold out whole bug-pattern families so the test set is not a copy of training."""

from __future__ import annotations

import numpy as np
import pandas as pd


def grouped_holdout(
    df: pd.DataFrame,
    group_col: str = "family",
    stratify_col: str = "label",
    test_frac: float = 0.25,
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Keep every row from a family on the same side of the split.

    Families are held out separately inside each label, so every label
    still appears in both train and test.
    """
    rng = np.random.default_rng(seed)
    test_groups: list[str] = []
    for _, part in df.groupby(stratify_col, sort=True):
        groups = np.array(sorted(part[group_col].unique()))
        rng.shuffle(groups)
        n_test = int(round(len(groups) * test_frac))
        n_test = min(max(n_test, 1), len(groups) - 1)
        test_groups.extend(groups[:n_test].tolist())

    mask = df[group_col].isin(test_groups)
    train = df.loc[~mask].reset_index(drop=True)
    test = df.loc[mask].reset_index(drop=True)
    return train, test
