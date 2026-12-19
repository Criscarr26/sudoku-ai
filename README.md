# Sudoku agent with constraint propagation

A Python agent that solves **diagonal Sudoku** (the two main diagonals must also contain 1–9) by combining constraint-propagation techniques with depth-first search. It was created as an Intelligent Programming project at ITLA.

## Problem

Solve a 9 x 9 Sudoku while enforcing the usual row, column, and 3 x 3 box rules, plus the requirement that both main diagonals contain each digit from 1 to 9 exactly once.

## Features

- Elimination using row, column, box, and diagonal peers.
- Only-choice propagation when a digit has one possible cell in a unit.
- Naked-twins propagation.
- Depth-first search when propagation stalls, branching on the cell with the fewest candidates.
- Automated validation of solutions, original clues, and invalid input.

## How it works

1. The 81-character grid is converted into candidate digits for each cell.
2. The solver repeatedly applies elimination, only-choice, and naked-twins rules until the grid stops changing or a contradiction is found.
3. If cells remain unresolved, recursive depth-first search tries the cell with the fewest candidates and propagates each choice.
4. It returns a mapping from cell names such as `A1` to digits, or `False` when the puzzle has no solution.

## Stack

- Python 3.8 or newer
- Python standard library at runtime
- pytest for automated tests

## Structure

- [`agente_sudoku.py`](agente_sudoku.py) — the complete solver
- [`Agente_Sudoku.ipynb`](Agente_Sudoku.ipynb) — original notebook (Google Colab)
- [`docs/`](docs/) — document about the agent's improvements
- [`tests/test_agent.py`](tests/test_agent.py) — solution and input validation tests
- `.github/workflows/` — automated test workflow

## Setup

Create a virtual environment and install the test dependency:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

The solver itself uses only the Python standard library.

## Usage

```python
from agente_sudoku import solve

grid = "2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3"
solution = solve(grid)  # dict such as {'A1': '2', ...}, or False if unsolvable
```

The grid is an 81-character string (`.` means an empty cell), read row by row. Only digits `1` through `9` and periods are accepted. Invalid grid types, lengths, or characters raise `ValueError`.

## Tests

Run the automated suite with:

```bash
python -m pytest -q
```

Tests solve a diagonal Sudoku, check that every row, column, box, and both diagonals contain 1–9, confirm that given digits are preserved, and cover invalid and unsolvable input.

## Synthetic data and simulations

The puzzle embedded in `tests/test_agent.py` is a synthetic test fixture. It is included only to exercise solver behavior and is not a real user's puzzle.

## Limitations

- Search is recursive and can hit Python's recursion limit for unusually hard puzzles.
- The solver returns the first solution it finds and does not report whether a puzzle has multiple solutions.
- The implementation targets classic 9 x 9 diagonal Sudoku only.

## Next steps

- Add tests for puzzles with multiple valid solutions and for candidate propagation rules in isolation.
- Consider an iterative search option for puzzles that exceed Python's recursion depth.

## License

See [`LICENSE`](LICENSE).
