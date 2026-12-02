# Advent of Code : Day 02 - Fulminating Farmland
# https://adventofcode.com/2026/day/2


from collections.abc import Iterable
from itertools import pairwise

from src.helpers import Timer, load_input_data


MAPPING = {
    'r': 0, # red
    'o': 1, # orange
    'y': 2, # yellow
    'g': 3, # green
    'b': 4, # blue
    'v': 5, # violet
}

TRANSITION = [
    [6, 1, 2, 3, 4, 5],
    [5, 6, 1, 2, 3, 4],
    [4, 5, 6, 1, 2, 3],
    [3, 4, 5, 6, 1, 2],
    [2, 3, 4, 5, 6, 1],
    [1, 2, 3, 4, 5, 6],
]

def get_program_length(program: Iterable[str]) -> int:
    return sum(
        TRANSITION[MAPPING[s]][MAPPING[t]]
        for s, t in pairwise(program)
    )


def rearrange(program: str) -> str:
    return sorted(
        program,
        key=lambda c: (MAPPING[c] - 1)% 6,
        reverse=True
    )


def compute_nb_jumps(program: str) -> int:
    CHARS = set(program)

    offset = 0
    for i, c in enumerate("oygbvr"):
        if c in CHARS:
            offset = 5 - i
            break

    # 6 x len : one full circle of letters
    # -offset : number of jumps between different letters
    # -6      : compensating for additional 'r' in the beginning
    return 6 * len(program) - offset - 6


@Timer.timeit
def parse(data: str) -> list[str]:
    return 'r' + data


@Timer.timeit
def solve(data: str) -> tuple[int, int]:
    program = parse(data)
    part1 = get_program_length(program)
    # part2 = get_program_length(rearrange(program))
    part2 = compute_nb_jumps(program)

    return part1, part2


if __name__ == "__main__":
    print(solve(load_input_data(2026, 2)))
