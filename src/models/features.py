from __future__ import annotations

import numpy as np
import pandas as pd

def lists_to_X(df: pd.DataFrame, which: str = "su") -> np.ndarray:
    arrs = [np.array(v, dtype=float) for v in df[which].tolist()]
    max_len = max(len(a) for a in arrs)
    arrs = [a if len(a) == max_len else np.pad(a, (0, max_len - len(a))) for a in arrs]
    return np.vstack(arrs)

def df_to_X(df: pd.DataFrame, which: str = "su") -> np.ndarray:
    return lists_to_X(df, which=which)
