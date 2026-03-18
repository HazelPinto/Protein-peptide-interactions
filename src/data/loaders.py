from __future__ import annotations

import pandas as pd
from ast import literal_eval
from scipy.io import arff

from src.config.paths import JSON_TRAIN, JSON_TEST, NEGATOME_ARFF

def load_train_json() -> dict[int, pd.DataFrame]:
    return {k: pd.read_json(v) for k, v in JSON_TRAIN.items()}

def load_test_json() -> dict[int, pd.DataFrame]:
    return {k: pd.read_json(v) for k, v in JSON_TEST.items()}

def ensure_list_col(series: pd.Series) -> pd.Series:
    def conv(x):
        if isinstance(x, list):
            return x
        if isinstance(x, str):
            return literal_eval(x)
        return x
    return series.apply(conv)

def normalize_json_frames(frames: dict[int, pd.DataFrame]) -> dict[int, pd.DataFrame]:
    out = {}
    for length, df in frames.items():
        df = df.copy()
        for col in ["su", "co"]:
            if col in df.columns:
                df[col] = ensure_list_col(df[col])
        out[length] = df
    return out

def load_negatome_arff(length: int, representation: str = "sum") -> pd.DataFrame:
    data, _meta = arff.loadarff(NEGATOME_ARFF[length][representation])
    df = pd.DataFrame(data)
    for col in df.columns:
        if df[col].dtype == object:
            try:
                df[col] = df[col].str.decode("utf-8")
            except Exception:
                pass
    return df
