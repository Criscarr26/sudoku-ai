# -*- coding: utf-8 -*-
"""Constraint-based solver for diagonal Sudoku puzzles."""

rows = 'ABCDEFGHI'
cols = '123456789'

def cross(A, B):
    return [a + b for a in A for b in B]

boxes = cross(rows, cols)

row_units = [cross(r, cols) for r in rows]
column_units = [cross(rows, c) for c in cols]
square_units = [cross(rs, cs)
                for rs in ('ABC', 'DEF', 'GHI')
                for cs in ('123', '456', '789')]

diagonal1 = [[rows[i] + cols[i] for i in range(9)]]
diagonal2 = [[rows[i] + cols[8 - i] for i in range(9)]]

unitlist = row_units + column_units + square_units + diagonal1 + diagonal2

units = {box: [unit for unit in unitlist if box in unit] for box in boxes}
peers = {box: set(sum(units[box], [])) - {box} for box in boxes}

def eliminate(values):
    solved_values = [box for box in values if len(values[box]) == 1]
    for box in solved_values:
        digit = values[box]
        for peer in peers[box]:
            values[peer] = values[peer].replace(digit, '')
    return values

def only_choice(values):
    for unit in unitlist:
        for digit in '123456789':
            dplaces = [box for box in unit if digit in values[box]]
            if len(dplaces) == 1:
                values[dplaces[0]] = digit
    return values

def naked_twins(values):
    new_values = values.copy()
    twins = [box for box in values if len(values[box]) == 2]

    for box1 in twins:
        for box2 in peers[box1]:
            if values[box1] == values[box2]:
                common_peers = peers[box1].intersection(peers[box2])
                for peer in common_peers:
                    for digit in values[box1]:
                        new_values[peer] = new_values[peer].replace(digit, '')
    return new_values

def reduce_puzzle(values):
    stalled = False
    while not stalled:
        solved_before = len([box for box in values if len(values[box]) == 1])

        values = eliminate(values)
        values = only_choice(values)
        values = naked_twins(values)

        solved_after = len([box for box in values if len(values[box]) == 1])
        stalled = solved_before == solved_after

        if any(len(values[box]) == 0 for box in values):
            return False

    return values

def grid_values(grid):
    if not isinstance(grid, str) or len(grid) != 81:
        raise ValueError("A Sudoku grid must be an 81-character string.")

    chars = []
    for c in grid:
        if c == '.':
            chars.append('123456789')
        elif c in '123456789':
            chars.append(c)
        else:
            raise ValueError(f"Invalid Sudoku character: {c!r}")

    return dict(zip(boxes, chars))



def search(values):
    values = reduce_puzzle(values)
    if values is False:
        return False

    if all(len(values[box]) == 1 for box in boxes):
        return values

    n, box = min((len(values[box]), box) for box in boxes if len(values[box]) > 1)

    for value in values[box]:
        new_values = values.copy()
        new_values[box] = value
        attempt = search(new_values)
        if attempt:
            return attempt

    return False


def solve(grid):
    return search(grid_values(grid))
