"""Pure type definitions for the Sudoku game."""

from dataclasses import dataclass
from typing import NewType, Tuple, List

# Type aliases for clarity
Row = int
Column = int
Value = int
Difficulty = str

# Grid is a 9x9 matrix (list of lists) of integers
# None represents an empty cell
Grid = List[List[Value | None]]

# A Cell represents a position on the grid
@dataclass(frozen=True)
class Cell:
    row: Row
    column: Column
    value: Value

# A Pre-filled Cell represents a cell that cannot be changed
@dataclass(frozen=True)
class PrefilledCell:
    row: Row
    column: Column
    value: Value

# Initial puzzle state: a grid with some cells pre-filled
@dataclass(frozen=True)
class Puzzle:
    grid: Grid
    prefilled: Tuple[PrefilledCell, ...]

# Game state tracks the current progress
@dataclass
class GameState:
    puzzle: Puzzle
    current_grid: Grid
    mistakes: int
    difficulty: Difficulty

# Player input after parsing
@dataclass(frozen=True)
class PlayerMove:
    row: int
    column: int
    value: int
