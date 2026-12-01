from collections import Counter
from functools import reduce
import os
import sys

file_path = os.path.dirname(os.path.realpath(__file__))

sys.path.append(os.path.join(file_path, os.path.pardir, os.path.pardir))

from utils import file_util
from utils.timer import timer

def format_input(input: str) -> Counter:
    return Counter(input)

def solve_part_1(input: str) -> int:
    counter = format_input(input)
    return reduce(lambda x, y: x * y, ([int(i[0]) for i in counter.most_common(3)]), 1)

def solve_part_2(input: str) -> int:
    counter = format_input(input)
    return reduce(lambda x, y: x * y, ([int(i[0]) for i in counter.most_common(len(counter))[-3:]]), 1)

if __name__ == '__main__':
    input = file_util.read_lines(file_path + '/input.txt')
    
    timer(solve_part_1, 'Part 1', 10, input)
    timer(solve_part_2, 'Part 2', 10, input)