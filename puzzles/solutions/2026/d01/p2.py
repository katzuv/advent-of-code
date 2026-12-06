import collections
import sys

import p1


def get_answer(input_text: str):
    numbers = p1.get_numbers(input_text)
    counter = list(collections.Counter(numbers).items())
    counter.sort(key=lambda x: x[1])
    return counter[0][0] * counter[1][0] * counter[2][0]


if __name__ == "__main__":
    puzzle_input = sys.argv[1] if len(sys.argv) > 1 else p1.input_example
    print(get_answer(puzzle_input))
