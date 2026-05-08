"""Utility functions for the Sudoku game."""

from typing import List


def format_grid(grid: List[List[int | None]]) -> str:
    """Format a Sudoku grid as a human-readable string."""
    lines = []
    for i, row in enumerate(grid):
        if i > 0 and i % 3 == 0:
            lines.append("------+-------+------")
        row_str = " ".join(str(v) if v is not None else "." for v in row)
        line = ""
        for j, char in enumerate(row_str):
            if j > 0 and j % 6 == 0:
                line += "| "
            line += char
        lines.append(line)
    return "\n".join(lines)


def get_row_cells(row: int) -> List[tuple[int, int]]:
    """Get all cell coordinates in a row."""
    return [(row, col) for col in range(9)]


def get_col_cells(col: int) -> List[tuple[int, int]]:
    """Get all cell coordinates in a column."""
    return [(row, col) for row in range(9)]


def get_subgrid_cells(row: int, col: int) -> List[tuple[int, int]]:
    """Get all cell coordinates in the 3x3 subgrid containing (row, col)."""
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    return [
        (r, c)
        for r in range(start_row, start_row + 3)
        for c in range(start_col, start_col + 3)
    ]


def get_box_boundary(row: int, col: int) -> tuple[int, int, int, int]:
    """Get the boundaries of the 3x3 subgrid containing (row, col)."""
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    return start_row, start_row + 2, start_col, start_col + 2
