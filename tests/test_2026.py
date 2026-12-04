# Advent of Code 2026

from src.helpers import load_input_data


def test_day_01():
    from src.y2026.d01 import solve

    res1, res2 = solve(load_input_data(2026, 1))

    assert res1 == 108_962_172, f"Part1 = {res1}"
    assert res2 == 7_919_340, f"Part2 = {res2}"


def test_day_02():
    from src.y2026.d02 import solve

    res1, res2 = solve(load_input_data(2026, 2))

    assert res1 == 3_625, f"Part1 = {res1}"
    assert res2 == 6_007, f"Part2 = {res2}"


def test_day_03():
    from src.y2026.d03 import solve

    res1, res2 = solve(load_input_data(2026, 3))

    assert res1 == 415, f"Part1 = {res1}"
    assert res2 == 2_553, f"Part2 = {res2}"


"""
def test_day_04():
    from src.y2026.d04 import solve

    res1, res2 = solve(load_input_data(2026, 4))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_05():
    from src.y2026.d05 import solve

    res1, res2 = solve(load_input_data(2026, 5))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_06():
    from src.y2026.d06 import solve

    res1, res2 = solve(load_input_data(2026, 6))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_07():
    from src.y2026.d07 import solve

    res1, res2 = solve(load_input_data(2026, 7))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_08():
    from src.y2026.d08 import solve

    res1, res2 = solve(load_input_data(2026, 8))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_09():
    from src.y2026.d09 import solve

    res1, res2 = solve(load_input_data(2026, 9))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_10():
    from src.y2026.d10 import solve

    res1, res2 = solve(load_input_data(2026, 10))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_11():
    from src.y2026.d11 import solve

    res1, res2 = solve(load_input_data(2026, 11))

    assert res1 == -1, f"Part1 = {res1}"
    assert res2 == -1, f"Part2 = {res2}"


def test_day_12():
    from src.y2026.d12 import solve

    res1 = solve(load_input_data(2026, 12))

    assert res1 == -1, f"Part1 = {res1}"
"""