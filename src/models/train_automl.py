from __future__ import annotations

import shutil
from pathlib import Path

import pandas as pd
from supervised.automl import AutoML

from src.config.paths import CASES_DIR, OUTPUTS
from src.models.features import lists_to_X
from src.models.evaluate import evaluate_predictions
from src.utils.io import load_pickle

def train_one_model(df_train: pd.DataFrame, df_valid: pd.DataFrame, which: str, model_path: Path) -> dict:
    X_train = lists_to_X(df_train, which=which)
    y_train = df_train["categoria"].astype(int).values

    X_valid = lists_to_X(df_valid, which=which)
    y_valid = df_valid["categoria"].astype(int).values

    if model_path.exists():
        shutil.rmtree(model_path)

    automl = AutoML(
        results_path=str(model_path),
        mode="Compete",
        explain_level=2,
        eval_metric="f1",
        validation_strategy={
            "validation_type": "kfold",
            "k_folds": 4,
            "shuffle": False,
            "stratify": True,
        },
        algorithms=["LightGBM", "Xgboost", "CatBoost", "Random Forest", "Neural Network"],
        total_time_limit=3600,
    )

    automl.fit(X_train, y_train)
    y_pred = automl.predict(X_valid)
    metrics = evaluate_predictions(y_valid, y_pred)
    return metrics

def run_all_cases() -> pd.DataFrame:
    rows = []
    for case_idx in [1, 2, 3, 4]:
        train_df = load_pickle(CASES_DIR / f"train_case{case_idx}.pkl")
        valid_df = load_pickle(CASES_DIR / f"valid_case{case_idx}.pkl")

        for length in sorted(train_df["length"].unique()):
            tr = train_df[train_df["length"] == length].copy()
            va = valid_df[valid_df["length"] == length].copy()
            for which in ["su", "co"]:
                if which not in tr.columns or which not in va.columns:
                    continue
                model_dir = OUTPUTS / "mljar_runs" / f"case{case_idx}_len{length}_{which}"
                metrics = train_one_model(tr, va, which, model_dir)
                metrics.update({"case": case_idx, "length": int(length), "representation": which})
                rows.append(metrics)

    results = pd.DataFrame(rows)
    results.to_csv(OUTPUTS / "metrics" / "automl_results.csv", index=False)
    return results

if __name__ == "__main__":
    df = run_all_cases()
    print(df)
