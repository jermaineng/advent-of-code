from helpers import ints
from collections import Counter
from math import prod

def top3_product(nums: str, most_common: bool) -> int:
    freq = Counter(ints(nums)).most_common()
    selected = freq[:3] if most_common else freq[-3:]
    return prod(num for num, _ in selected)


def part1(input: str):
    return top3_product(input, most_common=True)


def part2(input: str):
    return top3_product(input, most_common=False)