import pytest

from agente_sudoku import grid_values, solve

# Synthetic diagonal Sudoku puzzle used only for the automated tests.
PUZZLE = "2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3"
ROWS, COLS = "ABCDEFGHI", "123456789"


def units():
    yield from ([r + c for c in COLS] for r in ROWS)
    yield from ([r + c for r in ROWS] for c in COLS)
    yield from ([r + c for r in rs for c in cs] for rs in ("ABC", "DEF", "GHI") for cs in ("123", "456", "789"))
    yield [r + c for r, c in zip(ROWS, COLS)]
    yield [r + c for r, c in zip(ROWS, reversed(COLS))]


def test_solves_a_diagonal_sudoku():
    solution = solve(PUZZLE)
    for unit in units():
        assert sorted(solution[box] for box in unit) == list(COLS)


def test_keeps_the_given_digits():
    solution = solve(PUZZLE)
    boxes = [r + c for r in ROWS for c in COLS]
    assert all(solution[box] == digit for box, digit in zip(boxes, PUZZLE) if digit != ".")


@pytest.mark.parametrize("grid", ["", "." * 80, None])
def test_rejects_grid_with_invalid_length_or_type(grid):
    with pytest.raises(ValueError, match="81-character string"):
        grid_values(grid)


def test_rejects_characters_outside_digits_and_periods():
    with pytest.raises(ValueError, match="Invalid Sudoku character"):
        grid_values("0" + "." * 80)


def test_returns_false_when_givens_make_the_puzzle_unsolvable():
    assert solve("11" + "." * 79) is False
