from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.entropy import compute_entropy


COUNTER_COLUMNS = [
    "comparisons",
    "true_branches",
    "false_branches",
    "loop_iterations",
    "recursive_calls",
    "max_recursion_depth",
]


def main() -> None:
    Path("results/data").mkdir(parents=True, exist_ok=True)

    df = pd.read_csv("results/data/structure_results.csv")

    rows = []

    for _, row in df.iterrows():
        if row["status"] != "OK":
            entropy = None
        else:
            counters = {
                column: row[column]
                for column in COUNTER_COLUMNS
            }
            entropy = compute_entropy(counters)

        rows.append(
            {
                "case": row["case"],
                "size": row["size"],
                "algorithm": row["algorithm"],
                "status": row["status"],
                "entropy": entropy,
            }
        )

    entropy_df = pd.DataFrame(rows)

    output_path = "results/data/entropy_results.csv"
    entropy_df.to_csv(output_path, index=False)

    print(entropy_df.to_string(index=False))
    print(f"\nEntropy results saved to: {output_path}")


if __name__ == "__main__":
    main()