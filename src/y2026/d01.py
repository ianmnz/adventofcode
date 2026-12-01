# Advent of Code : Day 01 - Dusty Shed
# https://adventofcode.com/2026/day/1

from collections import Counter
from functools import reduce
from heapq import nlargest, nsmallest
from operator import itemgetter

from src.helpers import Timer, load_input_data


def get_product_of_each_end(counter: Counter[int, int], n: int = 3) -> int:
    return (
        reduce(lambda acc, kv: acc * kv[0], seq, 1)
        for seq in
        (
            nlargest(n, counter.items(), key=itemgetter(1)),
            nsmallest(n, counter.items(), key=itemgetter(1))
        )
    )


@Timer.timeit
def parse(data: str) -> Counter[int, int]:
    return Counter(
        int(val) for val in data.splitlines()
    )


@Timer.timeit
def solve(data: str) -> tuple[int, int]:
    counter = parse(data)
    part1, part2 = get_product_of_each_end(counter)

    return part1, part2


if __name__ == "__main__":
    print(solve(load_input_data(2026, 1)))
