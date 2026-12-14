import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([2, 2, 1, 2], [1, 2, 2, 2]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_accepts_an_iterable_and_does_not_modify_input():
    numbers = [3, 1, 2]

    result = bubble_sort(iter(numbers))

    assert result == [1, 2, 3]
    assert numbers == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([5], 25),
        ([0, 0, 0], 0),
        ([-2, 3], 13),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(iter(numbers)) == expected
