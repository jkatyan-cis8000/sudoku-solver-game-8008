"""Puzzle generation provider for creating valid Sudoku puzzles."""

import random
from src.types import Grid, Puzzle, PrefilledCell
from src.config import GRID_SIZE, DIFFICULTY_EMPTY_CELLS, EASY, MEDIUM, HARD, EXPERT


def generate_puzzle(difficulty: str = EASY) -> Puzzle:
    """Generate a new Sudoku puzzle with the specified difficulty."""
    # Start with a solved grid
    base_grid = _generate_solved_grid()
    
    # Remove cells based on difficulty
    empty_cells = DIFFICULTY_EMPTY_CELLS.get(difficulty, DIFFICULTY_EMPTY_CELLS[EASY])
    
    # Create a copy and remove cells
    puzzle_grid = [row[:] for row in base_grid]
    cells = [(r, c) for r in range(GRID_SIZE) for c in range(GRID_SIZE)]
    random.shuffle(cells)
    
    removed = 0
    for row, col in cells:
        if removed >= empty_cells:
            break
        puzzle_grid[row][col] = None
        removed += 1
    
    # Record pre-filled cells
    prefilled = []
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            if puzzle_grid[r][c] is not None:
                prefilled.append(PrefilledCell(r, c, puzzle_grid[r][c]))
    
    return Puzzle(grid=puzzle_grid, prefilled=tuple(prefilled))


def _generate_solved_grid() -> Grid:
    """Generate a fully solved Sudoku grid."""
    grid = [[None for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    _solve_grid_recursive(grid)
    return grid


def _solve_grid_recursive(grid: Grid) -> bool:
    """Recursively solve the grid using backtracking."""
    row, col = _find_empty_cell(grid)
    if row is None:
        return True  # Grid is full
    
    # Try values in random order for variety
    values = list(range(1, GRID_SIZE + 1))
    random.shuffle(values)
    
    for value in values:
        if _is_valid_for_generation(grid, row, col, value):
            grid[row][col] = value
            if _solve_grid_recursive(grid):
                return True
            grid[row][col] = None
    
    return False


def _find_empty_cell(grid: Grid) -> tuple[int | None, int | None]:
    """Find the next empty cell in the grid."""
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if grid[row][col] is None:
                return row, col
    return None, None


def _is_valid_for_generation(grid: Grid, row: int, col: int, value: int) -> bool:
    """Check if placing value at (row, col) is valid for generation."""
    # Check row
    for c in range(GRID_SIZE):
        if grid[row][c] == value:
            return False
    
    # Check column
    for r in range(GRID_SIZE):
        if grid[r][col] == value:
            return False
    
    # Check 3x3 subgrid
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if grid[r][c] == value:
                return False
    
    return True
