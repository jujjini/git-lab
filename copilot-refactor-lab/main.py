"""Provide simple sorting and numeric helper functions.

This module includes:

* ``bubble_sort``: sort an iterable of integers without modifying the input.
* ``sum_of_squares``: calculate the sum of squared integer values.

Example:
    >>> bubble_sort([3, 1, 2])
    [1, 2, 3]
    >>> sum_of_squares([1, 2, 3])
    14
"""

from collections.abc import Iterable


def bubble_sort(numbers: Iterable[int]) -> list[int]:
    """Return a new list containing the integers in ascending order.

    Args:
        numbers: An iterable of integers to sort.

    Returns:
        A new list containing the integers in ascending order.

    Examples:
        >>> bubble_sort([64, 34, 25, 12, 22, 11, 90])
        [11, 12, 22, 25, 34, 64, 90]
    """
    # This function has been refactored for efficiency and readability.
    sorted_numbers = list(numbers)

    for end_index in range(len(sorted_numbers) - 1, 0, -1):
        swapped = False

        for index in range(end_index):
            if sorted_numbers[index] > sorted_numbers[index + 1]:
                sorted_numbers[index], sorted_numbers[index + 1] = (
                    sorted_numbers[index + 1],
                    sorted_numbers[index],
                )
                swapped = True

        if not swapped:
            break

    return sorted_numbers


def sum_of_squares(numbers: Iterable[int]) -> int:
    """Calculate the sum of the squares of the provided integers.

    Args:
        numbers: An iterable of integers whose squares are summed.

    Returns:
        The sum of each integer multiplied by itself.

    Examples:
        >>> sum_of_squares([1, 2, 3])
        14
        >>> sum_of_squares([])
        0
    """
    # This function has been simplified using a generator expression.
    return sum(number**2 for number in numbers)


def main() -> None:
    """Demonstrate the sorting and sum-of-squares helpers.

    The function creates a small unsorted sample, prints its sorted copy, and
    prints the sum of its squared values.

    Returns:
        None. Results are written to standard output.

    Examples:
        >>> # main() prints a sorted list and a numeric result.
    """
    sample = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(sample))
    print(sum_of_squares(sample))


if __name__ == "__main__":
    main()
