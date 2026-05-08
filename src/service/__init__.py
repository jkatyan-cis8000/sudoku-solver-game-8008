"""Service layer for Sudoku game logic."""

from src.types import Grid, GameState, Puzzle, Cell, PlayerMove
from src.config import GRID_SIZE


def validate_move(game_state: GameState, move: PlayerMove) -> bool:
    """Validate if a move is legal according to Sudoku rules."""
    grid = game_state.current_grid
    
    # Check if cell is already filled
    if grid[move.row][move.column] is not None:
        return False
    
    # Check row
    for c in range(GRID_SIZE):
        if c != move.column and grid[move.row][c] == move.value:
            return False
    
    # Check column
    for r in range(GRID_SIZE):
        if r != move.row and grid[r][move.column] == move.value:
            return False
    
    # Check 3x3 subgrid
    start_row = (move.row // 3) * 3
    start_col = (move.column // 3) * 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if (r != move.row or c != move.column) and grid[r][c] == move.value:
                return False
    
    return True


def make_move(game_state: GameState, move: PlayerMove) -> tuple[GameState, bool]:
    """
    Attempt to make a move. Returns the new game state and whether it was correct.
    """
    if not validate_move(game_state, move):
        return game_state, False
    
    # Create new grid with the move
    new_grid = [row[:] for row in game_state.current_grid]
    new_grid[move.row][move.column] = move.value
    
    # Check if it's a mistake (value conflicts with existing)
    is_correct = True
    if not _check_move_no_conflicts(new_grid, move.row, move.column, move.value):
        is_correct = False
    
    new_state = GameState(
        puzzle=game_state.puzzle,
        current_grid=new_grid,
        mistakes=game_state.mistakes + (0 if is_correct else 1),
        difficulty=game_state.difficulty
    )
    
    return new_state, is_correct


def _check_move_no_conflicts(grid: Grid, row: int, col: int, value: int) -> bool:
    """Check if placing value at (row, col) creates any conflicts."""
    # Check row
    for c in range(GRID_SIZE):
        if c != col and grid[row][c] == value:
            return False
    
    # Check column
    for r in range(GRID_SIZE):
        if r != row and grid[r][col] == value:
            return False
    
    # Check 3x3 subgrid
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if (r != row or c != col) and grid[r][c] == value:
                return False
    
    return True


def check_win(game_state: GameState) -> bool:
    """Check if the puzzle is solved correctly."""
    grid = game_state.current_grid
    
    # Check if grid is full
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if grid[row][col] is None:
                return False
    
    # Verify no conflicts in any row, column, or subgrid
    for i in range(GRID_SIZE):
        if not _is_valid_unit([grid[i][c] for c in range(GRID_SIZE)]):
            return False
        if not _is_valid_unit([grid[r][i] for r in range(GRID_SIZE)]):
            return False
    
    for start_row in range(0, GRID_SIZE, 3):
        for start_col in range(0, GRID_SIZE, 3):
            subgrid = []
            for r in range(start_row, start_row + 3):
                for c in range(start_col, start_col + 3):
                    subgrid.append(grid[r][c])
            if not _is_valid_unit(subgrid):
                return False
    
    return True


def _is_valid_unit(unit: list[int | None]) -> bool:
    """Check if a unit (row/col/subgrid) contains digits 1-9 exactly once."""
    values = [v for v in unit if v is not None]
    return len(values) == len(set(values)) == GRID_SIZE


def solve_sudoku(grid: Grid) -> Grid | None:
    """
    Solve a Sudoku puzzle using backtracking.
    Returns the solved grid or None if no solution exists.
    """
    grid_copy = [row[:] for row in grid]
    if _solve_recursive(grid_copy):
        return grid_copy
    return None


def _solve_recursive(grid: Grid) -> bool:
    """Recursively solve the grid using backtracking."""
    row, col = _find_empty(grid)
    if row is None:
        return True  # Solved
    
    for value in range(1, GRID_SIZE + 1):
        if _is_valid(grid, row, col, value):
            grid[row][col] = value
            if _solve_recursive(grid):
                return True
            grid[row][col] = None
    
    return False


def _find_empty(grid: Grid) -> tuple[int | None, int | None]:
    """Find the next empty cell."""
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if grid[row][col] is None:
                return row, col
    return None, None


def _is_valid(grid: Grid, row: int, col: int, value: int) -> bool:
    """Check if placing value at (row, col) is valid."""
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
