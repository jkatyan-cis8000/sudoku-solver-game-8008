# Sudoku Game

A classic 9x9 Sudoku puzzle game with built-in mistake checking and completion validation.

## Architecture

The game follows a layered architecture:

- **types**: Pure type definitions
- **config**: Constants and settings
- **utils**: Helper functions
- **providers**: Cross-cutting concerns (puzzle generation)
- **repo**: Persistence layer
- **service**: Business logic
- **runtime**: Orchestration
- **ui**: Command line interface

## Running the Game

```bash
python main.py
```

## Running the Linter

```bash
python lint.py
```

## Rules

- Each row, column, and 3x3 subgrid must contain digits 1-9 exactly once
- Mistakes are tracked and displayed
- Game can be saved and resumed
- Multiple difficulty levels available
