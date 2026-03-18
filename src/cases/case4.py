from __future__ import annotations

import random
import warnings
from ast import literal_eval

import numpy as np
import pandas as pd

from src.data.loaders import load_train_json, load_test_json, normalize_json_frames
from src.data.negatome import load_arff_negatives
from src.utils.io import save_pickle
from src.config.paths import CASES_DIR

RANDOM_STATE = 42
random.seed(RANDOM_STATE)
np.random.seed(RANDOM_STATE)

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
    L = max(len(a) for a in arrs)
    arrs = [a if len(a)==L else np.pad(a, (0, L-len(a))) for a in arrs]
    return np.vstack(arrs)

def _label_frames(pos_df: pd.DataFrame, neg_df: pd.DataFrame) -> pd.DataFrame:
    pos_df = pos_df.copy()
    neg_df = neg_df.copy()
    pos_df["categoria"] = 1
    neg_df["categoria"] = 0
    return pd.concat([pos_df, neg_df], ignore_index=True)

def _pack_case_dict(train_parts: dict[int, pd.DataFrame], valid_parts: dict[int, pd.DataFrame]) -> tuple[pd.DataFrame, pd.DataFrame]:
    train_df = pd.concat(train_parts, names=["length"]).reset_index(level=0).rename(columns={"level_0": "length"})
    valid_df = pd.concat(valid_parts, names=["length"]).reset_index(level=0).rename(columns={"level_0": "length"})
    return train_df, valid_df

def load_arff_negatives_case4(length: int) -> pd.DataFrame:
    return load_arff_negatives(length, representation="sum")

def pack_df(pos_df: pd.DataFrame, neg_df: pd.DataFrame) -> pd.DataFrame:
    pos_df = pos_df.copy()
    neg_df = neg_df.copy()
    pos_df["categoria"] = 1
    neg_df["categoria"] = 0
    return pd.concat([pos_df, neg_df], ignore_index=True)

def synthesize_negatives(df_pos: pd.DataFrame, n_samples: int) -> pd.DataFrame:
    neg = df_pos.sample(n=min(len(df_pos), n_samples), random_state=RANDOM_STATE).copy()
    neg["categoria"] = 0
    return neg

def has_conflicts(df_a: pd.DataFrame, df_b: pd.DataFrame, cols: list[str] | None = None) -> bool:
    cols = cols or [c for c in ["prot_id", "pep_id"] if c in df_a.columns and c in df_b.columns]
    if len(cols) < 2:
        return False
    set_a = set(map(tuple, df_a[cols].astype(str).values.tolist()))
    set_b = set(map(tuple, df_b[cols].astype(str).values.tolist()))
    return len(set_a & set_b) > 0

def build_case4() -> tuple[pd.DataFrame, pd.DataFrame]:
    train_json = normalize_json_frames(load_train_json())
    test_json = normalize_json_frames(load_test_json())

    train_parts = {}
    valid_parts = {}
    for length, df_train in train_json.items():
        train_parts[length] = pack_df(df_train, synthesize_negatives(df_train, len(df_train)))
    for length, df_test in test_json.items():
        valid_parts[length] = pack_df(df_test, synthesize_negatives(df_test, len(df_test)))
    return _pack_case_dict(train_parts, valid_parts)

def save_case4() -> None:
    train_df, valid_df = build_case4()
    save_pickle(train_df, CASES_DIR / "train_case4.pkl")
    save_pickle(valid_df, CASES_DIR / "valid_case4.pkl")
    print("Caso 4 guardado.")

if __name__ == "__main__":
    save_case4()
