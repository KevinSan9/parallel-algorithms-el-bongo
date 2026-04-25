"""
Sorting algorithms for the experimental project of algorithmic complexity.
The algorithms usedd here are:
- Bubble Sort
- Insertion Sort
- Merge Sort
- Quicksort (with the first element as pivot)
- Quicksort (with a random element as pivot)

"""

from __future__ import annotations

import random


def bubble_sort(arr: list[int]) -> list[int]:
    """
    Bubble sort algorithm.
    Returns a new list sorted in ascending order.
    """
    result = arr.copy()
    n = len(result)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


def insertion_sort(arr: list[int]) -> list[int]:
    """
    Sorts a list using the insertion sort algorithm.
    Returns a new list sorted in ascending order.
    """
    result = arr.copy()

    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result


def merge_sort(arr: list[int]) -> list[int]:
    """
    Sorts a list using the merge sort algorithm.
    Returns a new list sorted in ascending order.

    """
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    """
    Merges two lists into one list, sorted.
    """
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


def quicksort(arr: list[int]) -> list[int]:
    """
    Sorts a list using quicksort with the first element as pivot.

    Returns a new list sorted in ascending order.
    """
    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[0]
    less = []
    equal = []
    greater = []

    for value in arr:
        if value < pivot:
            less.append(value)
        elif value > pivot:
            greater.append(value)
        else:
            equal.append(value)

    return quicksort(less) + equal + quicksort(greater)


def quicksort_random(arr: list[int]) -> list[int]:
    """
    Sorts a list using quicksort with a random pivot.
    """
    if len(arr) <= 1:
        return arr.copy()

    pivot = random.choice(arr)
    less = []
    equal = []
    greater = []

    for value in arr:
        if value < pivot:
            less.append(value)
        elif value > pivot:
            greater.append(value)
        else:
            equal.append(value)

    return quicksort_random(less) + equal + quicksort_random(greater)