from __future__ import annotations

import statistics
import time
import tracemalloc
from collections.abc import Callable


def benchmark_time(
    sort_func: Callable[[list[int]], list[int]],
    data: list[int],
    repeat: int = 5,
) -> float:
    times = []

    for _ in range(repeat):
        data_copy = data.copy()

        start = time.perf_counter()
        sorted_data = sort_func(data_copy)
        end = time.perf_counter()

        if sorted_data != sorted(data):
            raise ValueError(f"{sort_func.__name__} returned an incorrect result.")

        times.append(end - start)

    return statistics.median(times)


def benchmark_memory(
    sort_func: Callable[[list[int]], list[int]],
    data: list[int],
) -> int:
    data_copy = data.copy()

    tracemalloc.start()

    try:
        sorted_data = sort_func(data_copy)
        _, peak = tracemalloc.get_traced_memory()

    finally:
        tracemalloc.stop()

    if sorted_data != sorted(data):
        raise ValueError(f"{sort_func.__name__} returned an incorrect result.")

    return peak