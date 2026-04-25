from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.data_generation import generate_data
from src.instrumentation import (
    bubble_sort_instrumented,
    insertion_sort_instrumented,
    merge_sort_instrumented,
    quicksort_instrumented,
    quicksort_random_instrumented,
)


ALGORITHMS = {
    "bubble_sort": bubble_sort_instrumented,
    "insertion_sort": insertion_sort_instrumented,
    "merge_sort": merge_sort_instrumented,
    "quicksort_first_pivot": quicksort_instrumented,
    "quicksort_random_pivot": quicksort_random_instrumented,
}

CASES = ["random", "sorted", "reversed", "almost"]

SIZES = [100, 500, 1000, 2000, 5000, 10000]


def main() -> None:
    Path("results/data").mkdir(parents=True, exist_ok=True)

    rows = []

    for case in CASES:
        print(f"\nInput case: {case}")

        for size in SIZES:
            print(f"  Size n = {size}")

            data = generate_data(size, case, seed=42)

            for algorithm_name, algorithm in ALGORITHMS.items():
                print(f"    Instrumenting {algorithm_name}...", end=" ")

                try:
                    sorted_data, counters = algorithm(data)

                    if sorted_data != sorted(data):
                        raise ValueError(f"{algorithm_name} returned an incorrect result.")

                    print("OK")

                    row = {
                        "case": case,
                        "size": size,
                        "algorithm": algorithm_name,
                        "status": "OK",
                    }
                    row.update(counters)

                except RecursionError:
                    print("FAILED: recursion limit exceeded")

                    row = {
                        "case": case,
                        "size": size,
                        "algorithm": algorithm_name,
                        "status": "FAILED_RECURSION",
                        "comparisons": None,
                        "true_branches": None,
                        "false_branches": None,
                        "loop_iterations": None,
                        "recursive_calls": None,
                        "max_recursion_depth": None,
                    }

                rows.append(row)

    df = pd.DataFrame(rows)
    output_path = "results/data/structure_results.csv"
    df.to_csv(output_path, index=False)

    print(f"\nStructural instrumentation results saved to: {output_path}")


if __name__ == "__main__":
    main()