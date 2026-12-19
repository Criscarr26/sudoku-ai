# Sudoku agent with constraint propagation

Python agent that solves **diagonal Sudoku** (the two main diagonals must also
contain 1-9) by combining constraint-propagation techniques with depth-first
search. *Intelligent Programming* project (ITLA).

## Implemented strategies

1. **Eliminate** — removes from each cell the values already solved in its peers
   (row, column, box and diagonals).
2. **Only choice** — if a digit fits in only one cell of a unit, it is assigned.
3. **Naked twins** — detects twin cell pairs and removes their digits from the
   common peers.
4. **Search (DFS)** — when propagation stalls, it branches on the cell with the
   fewest candidates and solves recursively.

## Usage

```python
from agente_sudoku import solve

grid = '2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3'
solution = solve(grid)  # dict {'A1': '2', ...} or False if it has no solution
```

The grid is expressed as an 81-character string (`.` = empty cell), read row by row.

## Files

- [`agente_sudoku.py`](agente_sudoku.py) — the complete agent
- [`Agente_Sudoku.ipynb`](Agente_Sudoku.ipynb) — original notebook (Google Colab)
- [`docs/`](docs/) — document on the agent's improvements

## Tests

```bash
pip install pytest
python -m pytest -q
```

They solve a diagonal Sudoku and check that every row, column, box and both diagonals contain 1-9,
and that the given digits are kept.
