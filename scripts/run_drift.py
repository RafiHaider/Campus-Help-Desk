"""Run PSI + KS drift report on evaluation logs (and reference check)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.getcwd())
from monitoring.drift import drift_report


def run_simulated_check():
    rng = np.random.default_rng(0)
    ref_len = rng.lognormal(3.4, 0.4, 3000)
    cur_len = rng.lognormal(3.75, 0.5, 800)
    ref_lat = rng.gamma(4, 0.5, 3000)
    cur_lat = rng.gamma(4, 0.62, 800)
    same = rng.lognormal(3.4, 0.4, 800)
    print("=== Simulated Reference Check (Task 5.2) ===")
    print(
        pd.DataFrame(
            [
                drift_report("question_length (no change)", ref_len, same),
                drift_report("question_length (shifted)", ref_len, cur_len),
                drift_report("latency_s (+25%)", ref_lat, cur_lat),
            ]
        ).to_string(index=False)
    )
    print(
        "median length:",
        round(float(np.median(ref_len))),
        "->",
        round(float(np.median(cur_len))),
    )


def run_real_eval_check(ref_csv, cur_csv):
    ref_df = pd.read_csv(ref_csv)
    cur_df = pd.read_csv(cur_csv)
    print("\n=== Logged Evaluation Runs Drift Report ===")
    print(
        pd.DataFrame(
            [
                drift_report("question_len", ref_df["question_len"], cur_df["question_len"]),
                drift_report("latency_s", ref_df["seconds"], cur_df["seconds"]),
            ]
        ).to_string(index=False)
    )


if __name__ == "__main__":
    run_simulated_check()
    ref_path = "evals/baseline_rows.csv"
    cur_path = "evals/metrics_rows.csv"
    if os.path.isfile(ref_path) and os.path.isfile(cur_path):
        run_real_eval_check(ref_path, cur_path)
