"""
Generated datasets.
"""

from __future__ import annotations

import random


VALID_CASES = {"random", "sorted", "reversed", "almost"}


def generate_data(n: int, case: str, seed: int | None = None) -> list[int]:
    """
    Generates a list of integers with a specific input pattern.

    seed : int | None
        Random seed used for reproducibility.

    Returns a list[int].
    """
    if n < 0:
        raise ValueError("Dataset size n must be non-negative.")

    if case not in VALID_CASES:
        raise ValueError(f"Unknown case '{case}'. Valid cases are: {sorted(VALID_CASES)}")

    rng = random.Random(seed)

    if case == "random":
        return [rng.randint(0, n * 10) for _ in range(n)]

    if case == "sorted":
        return list(range(n))

    if case == "reversed":
        return list(range(n - 1, -1, -1))

    if case == "almost":
        data = list(range(n))

        if n <= 1:
            return data

        swaps = max(1, n // 20)  # approximately 5% small perturbations

        for _ in range(swaps):
            i = rng.randint(0, n - 1)
            j = rng.randint(0, n - 1)
            data[i], data[j] = data[j], data[i]

        return data

    raise RuntimeError("Unexpected dataset generation case.")