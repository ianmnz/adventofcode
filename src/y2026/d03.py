# Advent of Code : Day 03 - Foggy Forest
# https://adventofcode.com/2026/day/3


from itertools import combinations

from src.helpers import Timer, load_input_data


def count_squares(grid: set[complex]) -> tuple[int, int]:
    '''
    A square is defined by its corners A,B,C,D
        A ---- B
        |      |
        |      |
        D ---- C
    '''
    res_p, res_s = 0, 0

    for A, B in combinations(grid, 2):
        if abs(B) < abs(A):
            # A must be closer to the origin than B
            A, B = B, A

        if (A.real > B.real) or (A.imag >= B.imag):
            # Only keep Bs down-right to As
            continue

        l = B - A

        D = A - l * 1j
        C = D + l

        if {C, D} <= grid:
            if A.real == B.real: # parallel
                res_p += 1
            else: # sheared
                res_s += 1

    return res_p, res_p + res_s


@Timer.timeit
def parse(data: str) -> set[complex]:
    return {
        complex(i,j)
        for i, row in enumerate(data.splitlines())
        for j, c in enumerate(row) if c == "#"
    }


@Timer.timeit
def solve(data: str) -> tuple[int, int]:
    grid = parse(data)
    part1, part2 = count_squares(grid)

    return part1, part2


if __name__ == "__main__":
    print(solve(load_input_data(2026, 3)))
