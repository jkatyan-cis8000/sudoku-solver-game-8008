"""Repository layer for Sudoku game persistence."""

import json
from pathlib import Path
from src.types import GameState, Puzzle, PrefilledCell
from src.config import SAVE_FILE


class SaveRepository:
    """Handles saving and loading game state to disk."""
    
    def __init__(self, save_path: Path | None = None):
        self._save_path = save_path or Path(SAVE_FILE)
    
    def save_game(self, game_state: GameState) -> bool:
        """Save the current game state to disk."""
        try:
            data = {
                "puzzle": {
                    "grid": game_state.puzzle.grid,
                    "prefilled": [
                        {"row": p.row, "column": p.column, "value": p.value}
                        for p in game_state.puzzle.prefilled
                    ],
                },
                "current_grid": game_state.current_grid,
                "mistakes": game_state.mistakes,
                "difficulty": game_state.difficulty,
            }
            
            with open(self._save_path, "w") as f:
                json.dump(data, f, indent=2)
            
            return True
        except Exception:
            return False
    
    def load_game(self) -> GameState | None:
        """Load a saved game state from disk."""
        try:
            if not self._save_path.exists():
                return None
            
            with open(self._save_path, "r") as f:
                data = json.load(f)
            
            puzzle = Puzzle(
                grid=data["puzzle"]["grid"],
                prefilled=tuple(
                    PrefilledCell(**p) for p in data["puzzle"]["prefilled"]
                ),
            )
            
            return GameState(
                puzzle=puzzle,
                current_grid=data["current_grid"],
                mistakes=data["mistakes"],
                difficulty=data["difficulty"],
            )
        except Exception:
            return None
    
    def delete_save(self) -> bool:
        """Delete the saved game file."""
        try:
            if self._save_path.exists():
                self._save_path.unlink()
            return True
        except Exception:
            return False
