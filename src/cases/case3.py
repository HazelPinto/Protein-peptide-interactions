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

def gen_random_negatives_from_pos(df_pos: pd.DataFrame, n_samples: int) -> pd.DataFrame:
    neg = df_pos.sample(n=min(len(df_pos), n_samples), random_state=RANDOM_STATE).copy()
    neg["categoria"] = 0
    return neg

def make_train_case3_length(df_train: pd.DataFrame, length: int) -> pd.DataFrame:
    df = df_train.copy()
    if "categoria" not in df.columns:
        df["categoria"] = 1
    neg = gen_random_negatives_from_pos(df, len(df))
    # TODO: mezclar 50% decoys + 50% negatome real
    return pd.concat([df, neg], ignore_index=True)

def make_valid_case3_length(df_test: pd.DataFrame, length: int) -> pd.DataFrame:
    df = df_test.copy()
    if "categoria" not in df.columns:
        df["categoria"] = 1
    neg = gen_random_negatives_from_pos(df, len(df))
    return pd.concat([df, neg], ignore_index=True)

def build_case3() -> tuple[pd.DataFrame, pd.DataFrame]:
    train_json = normalize_json_frames(load_train_json())
    test_json = normalize_json_frames(load_test_json())
    train_parts = {length: make_train_case3_length(df, length) for length, df in train_json.items()}
    valid_parts = {length: make_valid_case3_length(df, length) for length, df in test_json.items()}
    return _pack_case_dict(train_parts, valid_parts)

def save_case3() -> None:
    train_df, valid_df = build_case3()
    save_pickle(train_df, CASES_DIR / "train_case3.pkl")
    save_pickle(valid_df, CASES_DIR / "valid_case3.pkl")
    print("Caso 3 guardado.")

if __name__ == "__main__":
    save_case3()
