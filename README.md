# Agente de Sudoku con propagación de restricciones

Agente en Python que resuelve **Sudoku diagonal** (las dos diagonales principales
también deben contener 1-9) combinando técnicas de propagación de restricciones con
búsqueda en profundidad. Proyecto de *Programación Inteligente* (ITLA).

## Estrategias implementadas

1. **Eliminate** — elimina de cada celda los valores ya resueltos en sus pares
   (fila, columna, caja y diagonales).
2. **Only choice** — si un dígito solo cabe en una celda de una unidad, se asigna.
3. **Naked twins** — detecta pares de celdas gemelas y elimina sus dígitos de los
   pares comunes.
4. **Search (DFS)** — cuando la propagación se estanca, ramifica por la celda con
   menos candidatos y resuelve recursivamente.

## Uso

```python
from agente_sudoku import solve

grid = '2.............62....1....7...6..8...3...9...7...6..4...4....8....52.............3'
solucion = solve(grid)  # dict {'A1': '2', ...} o False si no tiene solucion
```

El grid se expresa como cadena de 81 caracteres (`.` = celda vacía), leída por filas.

## Archivos

- [`agente_sudoku.py`](agente_sudoku.py) — el agente completo
- [`Agente_Sudoku.ipynb`](Agente_Sudoku.ipynb) — notebook original (Google Colab)
- [`docs/`](docs/) — documento sobre las mejoras del agente
