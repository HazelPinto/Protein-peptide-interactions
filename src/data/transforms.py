from __future__ import annotations

import numpy as np
import pandas as pd
from ast import literal_eval

def ensure_list_col(series: pd.Series) -> pd.Series:
    def conv(x):
        if isinstance(x, list):
            return x
        if isinstance(x, str):
            return literal_eval(x)
        return x
    return series.apply(conv)

def ct(value):
    if isinstance(value, str):
        return literal_eval(value)
    return value

def to_mat(series: pd.Series) -> np.ndarray:
    arrs = [np.array(ct(v), dtype=float) for v in series.tolist()]
    max_len = max(len(a) for a in arrs)
    arrs = [a if len(a) == max_len else np.pad(a, (0, max_len - len(a))) for a in arrs]
    return np.vstack(arrs)

def lists_to_X(df: pd.DataFrame, which: str = "su") -> np.ndarray:
    arrs = [np.array(v, dtype=float) for v in df[which].tolist()]
    max_len = max(len(a) for a in arrs)
    arrs = [a if len(a) == max_len else np.pad(a, (0, max_len - len(a))) for a in arrs]
    return np.vstack(arrs)

def df_to_X(df: pd.DataFrame, which: str = "su") -> np.ndarray:
    return lists_to_X(df, which=which)
