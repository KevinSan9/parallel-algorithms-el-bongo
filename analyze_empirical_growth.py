from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def compute_loglog_slope(df: pd.DataFrame, value_column: str) -> pd.DataFrame:
    results = []

    grouped = df.dropna().groupby(["case", "algorithm"])

    for (case, algorithm), group in grouped:
        group = group.sort_values("size")

        if len(group) < 3:
            continue

        x = np.log(group["size"].to_numpy(dtype=float))
        y = np.log(group[value_column].to_numpy(dtype=float))

        slope, intercept = np.polyfit(x, y, deg=1)

        results.append(
            {
                "case": case,
                "algorithm": algorithm,
                "metric": value_column,
                "empirical_exponent": slope,
                "intercept": intercept,
            }
        )

    return pd.DataFrame(results)


def main() -> None:
    Path("results/data").mkdir(parents=True, exist_ok=True)

    time_df = pd.read_csv("results/data/time_results.csv")
    memory_df = pd.read_csv("results/data/memory_results.csv")

    time_growth = compute_loglog_slope(time_df, "time_seconds")
    memory_growth = compute_loglog_slope(memory_df, "peak_memory_bytes")

    time_output = "results/data/time_empirical_growth.csv"
    memory_output = "results/data/memory_empirical_growth.csv"

    time_growth.to_csv(time_output, index=False)
    memory_growth.to_csv(memory_output, index=False)

    print("\nEmpirical growth for execution time:")
    print(time_growth.to_string(index=False))

    print("\nEmpirical growth for memory:")
    print(memory_growth.to_string(index=False))

    print(f"\nSaved: {time_output}")
    print(f"Saved: {memory_output}")


if __name__ == "__main__":
    main()