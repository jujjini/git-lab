"""Process numeric collections into sorted unique values and an average.

This module removes duplicate values, sorts the remaining values, and
calculates their arithmetic mean. It can also be executed directly to process
and display a sample collection.

Example:
    Process a list and print both results::

        unique, average = process_numbers([4, 2, 4, 1])
        print(unique)
        print(average)
"""

from collections.abc import Iterable


def process_numbers(
    numbers: Iterable[int | float],
) -> tuple[list[int | float], float]:
    """Remove duplicates, sort numbers, and calculate their average.

    The input iterable is consumed once. Duplicate values are removed before
    sorting, so the returned list contains each distinct value once. An empty
    iterable has no arithmetic mean; in that case, the function returns 0.0.

    Args:
        numbers: An iterable containing integer or floating-point values.
            The iterable may contain duplicate values.

    Returns:
        A two-item tuple. The first item is a sorted list of distinct values;
        the second item is their arithmetic mean as a float.

    Raises:
        TypeError: If the values cannot be compared or added by Python.

    Examples:
        >>> process_numbers([5, 2, 8, 2, 10, 5, 3])
        ([2, 3, 5, 8, 10], 5.6)
        >>> process_numbers([])
        ([], 0.0)
    """
    unique_numbers = sorted(set(numbers))
    average = sum(unique_numbers) / len(unique_numbers) if unique_numbers else 0.0
    return unique_numbers, average


def main() -> None:
    """Process and display a fixed sample collection.

    This function demonstrates :func:`process_numbers` using a predefined list
    containing duplicates. It prints the sorted unique values on the first line
    and their average on the second line.

    Returns:
        None. Results are written to standard output.

    Examples:
        Running this module directly::

            python data_processor.py

        Its output begins with a list of values, such as ``[2, 3, 5, 8, 10]``,

        followed by ``5.6``.
    """
    sample_numbers = [5, 2, 8, 2, 10, 5, 3]
    unique_numbers, average = process_numbers(sample_numbers)

    print(unique_numbers)
    print(average)


if __name__ == "__main__":
    main()
