import collections
import math
import sys

input_example = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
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
