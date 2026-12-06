import collections
import math
import sys

input_example = """
""".strip()


def get_numbers(input_str) -> list[int]:
    return [int(x) for x in input_str.split()]


def get_answer(input_text: str):
    numbers = get_numbers(input_text)
    counter = collections.Counter(numbers)
    three_most_common = counter.most_common(3)
    return math.prod(num for num, _ in three_most_common)


if __name__ == "__main__":
    puzzle_input = sys.argv[1] if len(sys.argv) > 1 else input_example
    print(get_answer(puzzle_input))
