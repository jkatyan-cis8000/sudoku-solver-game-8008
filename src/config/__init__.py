"""Constants for the Sudoku game."""

# Grid dimensions
GRID_SIZE = 9
SUBGRID_SIZE = 3

# Valid values for cells (1-9)
VALID_VALUES = tuple(range(1, GRID_SIZE + 1))

# Difficulty levels
EASY = "easy"
MEDIUM = "medium"
HARD = "hard"
EXPERT = "expert"

# Default number of empty cells by difficulty
DIFFICULTY_EMPTY_CELLS = {
    EASY: 30,
    MEDIUM: 40,
    HARD: 50,
    EXPERT: 60,
}

# File paths for persistence
SAVE_FILE = "sudoku_save.json"
