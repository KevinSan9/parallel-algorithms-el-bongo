from src.data_generation import generate_data
from src.sorting_algorithms import (
    bubble_sort,
    insertion_sort,
    merge_sort,
    quicksort,
    quicksort_random,
)


def test_sorting_algorithm(sort_func):
    test_cases = [
        [],
        [1],
        [2, 1],
        [5, 3, 1, 4, 2],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 2, 1, 2],
        [-1, 5, 0, -3, 2],
    ]

    for data in test_cases:
        original = data.copy()
        result = sort_func(data)

        assert result == sorted(data)
        assert data == original


def test_data_generation():
    cases = ["random", "sorted", "reversed", "almost"]

    for case in cases:
        data = generate_data(20, case, seed=123)

        assert len(data) == 20
        assert isinstance(data, list)

    assert generate_data(5, "sorted") == [0, 1, 2, 3, 4]
    assert generate_data(5, "reversed") == [4, 3, 2, 1, 0]


def main():
    algorithms = [
        bubble_sort,
        insertion_sort,
        merge_sort,
        quicksort,
        quicksort_random,
    ]

    for algorithm in algorithms:
        test_sorting_algorithm(algorithm)
        print(f"{algorithm.__name__}: OK")

    test_data_generation()
    print("generate_data: OK")


if __name__ == "__main__":
    main()