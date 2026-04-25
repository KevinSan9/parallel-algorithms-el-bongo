from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.benchmarking import benchmark_memory
from src.data_generation import generate_data
from src.sorting_algorithms import (
    bubble_sort,
    insertion_sort,
    merge_sort,
    quicksort,
    quicksort_random,
)


ALGORITHMS = {
    "bubble_sort": bubble_sort,
    "insertion_sort": insertion_sort,
    "merge_sort": merge_sort,
    "quicksort_first_pivot": quicksort,
    "quicksort_random_pivot": quicksort_random,
}

CASES = ["random", "sorted", "reversed", "almost"]

SIZES = [100, 500, 1000, 2000, 5000, 10000]


def main() -> None:
    Path("results/data").mkdir(parents=True, exist_ok=True)

    results = []

    for case in CASES:
        print(f"\nInput case: {case}")

        for size in SIZES:
            print(f"  Size n = {size}")

            data = generate_data(size, case, seed=42)

            for algorithm_name, algorithm in ALGORITHMS.items():
                print(f"    Measuring {algorithm_name}...", end=" ")

                try:
                    peak_memory = benchmark_memory(
                        sort_func=algorithm,
                        data=data,
                    )

                    print(f"{peak_memory} bytes")

                except RecursionError:
                    peak_memory = None
                    print("FAILED: recursion limit exceeded")

                results.append(
                    {
                        "case": case,
                        "size": size,
                        "algorithm": algorithm_name,
                        "peak_memory_bytes": peak_memory,
                    }
                )

    df = pd.DataFrame(results)
    output_path = "results/data/memory_results.csv"
    df.to_csv(output_path, index=False)

    print(f"\nMemory benchmark results saved to: {output_path}")


if __name__ == "__main__":
    main()