from __future__ import annotations

import pandas as pd
from scipy.io import arff
from src.config.paths import NEGATOME_ARFF

def load_arff_negatives(length: int, representation: str = "sum") -> pd.DataFrame:
    data, _meta = arff.loadarff(NEGATOME_ARFF[length][representation])
    df = pd.DataFrame(data)
    for col in df.columns:
        if df[col].dtype == object:
            try:
                df[col] = df[col].str.decode("utf-8")
            except Exception:
                pass
    return df

def negatome_pairs(df: pd.DataFrame) -> set[tuple]:
    cols = [c for c in ["prot_id", "pep_id"] if c in df.columns]
    if len(cols) >= 2:
        return set(map(tuple, df[cols[:2]].astype(str).values.tolist()))
    return set()
