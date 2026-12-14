#!/usr/bin/env python3
"""
Phase 4 Statistical Verification Script:
1. Paired Cluster Bootstrap (by qa_id, B=10,000, seed=20261115)
2. 2^3 Full Factorial Main Effects and Interaction Contrasts (N, F, S)
"""
import argparse
import numpy as np
import pandas as pd

def cluster_bootstrap_diff(df_a: pd.DataFrame, df_b: pd.DataFrame, metric_col: str, cluster_col: str = "qa_id", n_boot: int = 10000, seed: int = 20261115, alpha: float = 0.05):
    merged = pd.merge(df_a[["case_id", cluster_col, metric_col]], df_b[["case_id", metric_col]], on="case_id", suffixes=("_a", "_b"))
    clusters = merged[cluster_col].unique()
    grouped = {c: g for c, g in merged.groupby(cluster_col)}
    rng = np.random.default_rng(seed)
    diffs = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        sampled = rng.choice(clusters, size=len(clusters), replace=True)
        sub = pd.concat([grouped[c] for c in sampled], ignore_index=True)
        diffs[b] = (sub[f"{metric_col}_a"].mean() - sub[f"{metric_col}_b"].mean()) * 100.0
    obs = (merged[f"{metric_col}_a"].mean() - merged[f"{metric_col}_b"].mean()) * 100.0
    lo, hi = np.percentile(diffs, [100 * (alpha / 2), 100 * (1 - alpha / 2)])
    return {"diff_pp": float(obs), "ci_low": float(lo), "ci_high": float(hi), "n_cases": len(merged), "n_clusters": len(clusters)}

def compute_2x3_effects(cell_means: dict):
    """
    cell_means keys: tuples (N, F, S) in {0, 1}^3 -> float metric value (in %)
    """
    required = [(n, f, s) for n in (0, 1) for f in (0, 1) for s in (0, 1)]
    missing = [k for k in required if k not in cell_means]
    if missing:
        raise ValueError(f"Missing 2^3 factorial cells: {missing}")
    main_N = 0.25 * sum(cell_means[(1, f, s)] - cell_means[(0, f, s)] for f in (0, 1) for s in (0, 1))
    main_F = 0.25 * sum(cell_means[(n, 1, s)] - cell_means[(n, 0, s)] for n in (0, 1) for s in (0, 1))
    main_S = 0.25 * sum(cell_means[(n, f, 1)] - cell_means[(n, f, 0)] for n in (0, 1) for f in (0, 1))
    int_NF = 0.25 * sum((cell_means[(1, 1, s)] - cell_means[(1, 0, s)]) - (cell_means[(0, 1, s)] - cell_means[(0, 0, s)]) for s in (0, 1))
    int_NS = 0.25 * sum((cell_means[(1, f, 1)] - cell_means[(1, f, 0)]) - (cell_means[(0, f, 1)] - cell_means[(0, f, 0)]) for f in (0, 1))
    int_FS = 0.25 * sum((cell_means[(n, 1, 1)] - cell_means[(n, 1, 0)]) - (cell_means[(n, 0, 1)] - cell_means[(n, 0, 0)]) for n in (0, 1))
    int_NFS = 0.5 * (
        ((cell_means[(1, 1, 1)] - cell_means[(1, 0, 1)]) - (cell_means[(0, 1, 1)] - cell_means[(0, 0, 1)])) -
        ((cell_means[(1, 1, 0)] - cell_means[(1, 0, 0)]) - (cell_means[(0, 1, 0)] - cell_means[(0, 0, 0)]))
    )
    return {"Main_N": main_N, "Main_F": main_F, "Main_S": main_S, "Int_NF": int_NF, "Int_NS": int_NS, "Int_FS": int_FS, "Int_NFS": int_NFS}

if __name__ == "__main__":
    print("Ready for execution on verified case-level CSV tables.")
