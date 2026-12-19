
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

# Ensure the API key is available before importing product.
sys.path.insert(0, os.getcwd())


def git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            text=True
        ).strip()
    except Exception:
        return "unknown"


def evaluate(path="evals/questions.csv"):
    questions = pd.read_csv(path, keep_default_na=False)
    rows = []

    # Import the same answer function used by the live application.
    from product import answer

    for _, row in questions.iterrows():
        start = time.perf_counter()

        result = answer(row["question"], [])

        seconds = time.perf_counter() - start
        response = result["answer"]
        response_lower = response.lower()

        answerable = str(row["answerable"]).strip() in ("1", "True", "true")

        if answerable:
            required = str(row["must_include"]).strip().lower()
            ok = bool(required) and required in response_lower
        else:
            ok = (
                "could not find" in response_lower
                or "not in the documents" in response_lower
            )

        rows.append({
            "question": row["question"],
            "ok": ok,
            "seconds": seconds,
            "answerable": answerable
        })

    df = pd.DataFrame(rows)

    answerable_rows = df[df["answerable"]]
    refusal_rows = df[~df["answerable"]]

    metrics = {
        "n": int(len(df)),
        "accuracy": round(float(df["ok"].mean()), 4),
        "answerable_accuracy": round(
            float(answerable_rows["ok"].mean()), 4
        ) if len(answerable_rows) else 0.0,
        "refusal_accuracy": round(
            float(refusal_rows["ok"].mean()), 4
        ) if len(refusal_rows) else 0.0,
        "latency_p95_s": round(
            float(df["seconds"].quantile(0.95)), 3
        ),
        "commit": git_commit()
    }

    return df, metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="evals/metrics.json")
    parser.add_argument("--no-mlflow", action="store_true")
    args = parser.parse_args()

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)

    df, metrics = evaluate()

    with open(args.out, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2)

    rows_path = args.out.replace(".json", "_rows.csv")
    df.to_csv(rows_path, index=False)

    print(json.dumps(metrics, indent=2))

    if not args.no_mlflow:
        import mlflow

        mlflow.set_tracking_uri("sqlite:///mlflow.db")
        mlflow.set_experiment("campus-help-desk-evals")

        with mlflow.start_run(run_name=metrics["commit"]):
            mlflow.log_params({
                "model": os.getenv("MODEL", "configured-in-product.py"),
                "n_questions": metrics["n"]
            })

            mlflow.log_metrics({
                key: value
                for key, value in metrics.items()
                if isinstance(value, (int, float))
            })

            mlflow.log_artifact(rows_path)
