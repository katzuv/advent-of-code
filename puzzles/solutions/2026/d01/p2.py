import collections
import math
import sys

import p1


def get_answer(input_text: str):
    numbers = p1.get_numbers(input_text)
    least_common = collections.Counter(numbers).most_common()[-3:]
    return math.prod(num for num, _ in least_common)


if __name__ == "__main__":
    puzzle_input = sys.argv[1] if len(sys.argv) > 1 else p1.input_example
    print(get_answer(puzzle_input))
