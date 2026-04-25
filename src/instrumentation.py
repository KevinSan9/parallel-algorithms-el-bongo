from __future__ import annotations

import random


def _new_counters() -> dict[str, int]:
    return {
        "comparisons": 0,
        "true_branches": 0,
        "false_branches": 0,
        "loop_iterations": 0,
        "recursive_calls": 0,
        "max_recursion_depth": 0,
    }


def bubble_sort_instrumented(arr: list[int]) -> tuple[list[int], dict[str, int]]:
    result = arr.copy()
    n = len(result)
    counters = _new_counters()

    for i in range(n):
        swapped = False
        counters["loop_iterations"] += 1

        for j in range(0, n - i - 1):
            counters["loop_iterations"] += 1
            counters["comparisons"] += 1

            if result[j] > result[j + 1]:
                counters["true_branches"] += 1
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
            else:
                counters["false_branches"] += 1

        counters["comparisons"] += 1
        if not swapped:
            counters["true_branches"] += 1
            break
        else:
            counters["false_branches"] += 1

    return result, counters


def insertion_sort_instrumented(arr: list[int]) -> tuple[list[int], dict[str, int]]:
    result = arr.copy()
    counters = _new_counters()

    for i in range(1, len(result)):
        counters["loop_iterations"] += 1

        key = result[i]
        j = i - 1

        while j >= 0:
            counters["loop_iterations"] += 1
            counters["comparisons"] += 1

            if result[j] > key:
                counters["true_branches"] += 1
                result[j + 1] = result[j]
                j -= 1
            else:
                counters["false_branches"] += 1
                break

        result[j + 1] = key

    return result, counters


def merge_sort_instrumented(arr: list[int]) -> tuple[list[int], dict[str, int]]:
    counters = _new_counters()

    def merge_sort_recursive(data: list[int], depth: int) -> list[int]:
        counters["recursive_calls"] += 1
        counters["max_recursion_depth"] = max(counters["max_recursion_depth"], depth)

        counters["comparisons"] += 1
        if len(data) <= 1:
            counters["true_branches"] += 1
            return data.copy()
        else:
            counters["false_branches"] += 1

        mid = len(data) // 2
        left = merge_sort_recursive(data[:mid], depth + 1)
        right = merge_sort_recursive(data[mid:], depth + 1)

        return merge(left, right)

    def merge(left: list[int], right: list[int]) -> list[int]:
        merged = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            counters["loop_iterations"] += 1
            counters["comparisons"] += 1

            if left[i] <= right[j]:
                counters["true_branches"] += 1
                merged.append(left[i])
                i += 1
            else:
                counters["false_branches"] += 1
                merged.append(right[j])
                j += 1

        while i < len(left):
            counters["loop_iterations"] += 1
            merged.append(left[i])
            i += 1

        while j < len(right):
            counters["loop_iterations"] += 1
            merged.append(right[j])
            j += 1

        return merged

    sorted_data = merge_sort_recursive(arr, depth=1)
    return sorted_data, counters


def quicksort_instrumented(arr: list[int]) -> tuple[list[int], dict[str, int]]:
    counters = _new_counters()

    def quicksort_recursive(data: list[int], depth: int) -> list[int]:
        counters["recursive_calls"] += 1
        counters["max_recursion_depth"] = max(counters["max_recursion_depth"], depth)

        counters["comparisons"] += 1
        if len(data) <= 1:
            counters["true_branches"] += 1
            return data.copy()
        else:
            counters["false_branches"] += 1

        pivot = data[0]
        less = []
        equal = []
        greater = []

        for value in data:
            counters["loop_iterations"] += 1

            counters["comparisons"] += 1
            if value < pivot:
                counters["true_branches"] += 1
                less.append(value)
            else:
                counters["false_branches"] += 1

                counters["comparisons"] += 1
                if value > pivot:
                    counters["true_branches"] += 1
                    greater.append(value)
                else:
                    counters["false_branches"] += 1
                    equal.append(value)

        return (
            quicksort_recursive(less, depth + 1)
            + equal
            + quicksort_recursive(greater, depth + 1)
        )

    sorted_data = quicksort_recursive(arr, depth=1)
    return sorted_data, counters


def quicksort_random_instrumented(arr: list[int]) -> tuple[list[int], dict[str, int]]:
    counters = _new_counters()
    rng = random.Random(42)

    def quicksort_recursive(data: list[int], depth: int) -> list[int]:
        counters["recursive_calls"] += 1
        counters["max_recursion_depth"] = max(counters["max_recursion_depth"], depth)

        counters["comparisons"] += 1
        if len(data) <= 1:
            counters["true_branches"] += 1
            return data.copy()
        else:
            counters["false_branches"] += 1

        pivot = rng.choice(data)
        less = []
        equal = []
        greater = []

        for value in data:
            counters["loop_iterations"] += 1

            counters["comparisons"] += 1
            if value < pivot:
                counters["true_branches"] += 1
                less.append(value)
            else:
                counters["false_branches"] += 1

                counters["comparisons"] += 1
                if value > pivot:
                    counters["true_branches"] += 1
                    greater.append(value)
                else:
                    counters["false_branches"] += 1
                    equal.append(value)

        return (
            quicksort_recursive(less, depth + 1)
            + equal
            + quicksort_recursive(greater, depth + 1)
        )

    sorted_data = quicksort_recursive(arr, depth=1)
    return sorted_data, counters