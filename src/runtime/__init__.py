"""Runtime layer for Sudoku game orchestration."""

from src.types import GameState, Puzzle, PlayerMove
from src.config import EASY, MEDIUM, HARD, EXPERT
from src.providers import generate_puzzle
from src.repo import SaveRepository
from src.service import make_move, check_win
from src.ui import CommandLineUI


class SudokuGame:
    """Orchestrates the Sudoku game flow."""
    
    def __init__(self, ui: CommandLineUI, save_repo: SaveRepository):
        self._ui = ui
        self._save_repo = save_repo
        self._game_state: GameState | None = None
    
    def start_new_game(self, difficulty: str = EASY) -> None:
        """Start a new game with the specified difficulty."""
        puzzle = generate_puzzle(difficulty)
        self._game_state = GameState(
            puzzle=puzzle,
            current_grid=[row[:] for row in puzzle.grid],
            mistakes=0,
            difficulty=difficulty,
        )
        self._save_repo.delete_save()
        self._ui.show_grid(self._game_state.current_grid)
    
    def load_game(self) -> bool:
        """Load a saved game."""
        state = self._save_repo.load_game()
        if state is None:
            return False
        self._game_state = state
        self._ui.show_grid(self._game_state.current_grid)
        return True
    
    def handle_move(self, move: PlayerMove) -> bool:
        """Process a player's move."""
        if self._game_state is None:
            return False
        
        new_state, is_correct = make_move(self._game_state, move)
        self._game_state = new_state
        
        if not is_correct:
            self._ui.show_mistake()
        
        self._ui.show_grid(self._game_state.current_grid)
        
        if check_win(self._game_state):
            self._ui.show_victory(self._game_state.mistakes)
            self._save_repo.delete_save()
            self._game_state = None
            return True
        
        return False
    
    def get_game_state(self) -> GameState | None:
        """Get the current game state."""
        return self._game_state


def run_game_loop():
    """Main game loop."""
    ui = CommandLineUI()
    save_repo = SaveRepository()
    game = SudokuGame(ui, save_repo)
    
    ui.show_welcome()
    
    # Try to load saved game
    if save_repo.load_game():
        if ui.ask_continue_saved():
            game.load_game()
    
    # Start new game if needed
    if game.get_game_state() is None:
        difficulty = ui.select_difficulty()
        game.start_new_game(difficulty)
    
    # Main input loop
    while True:
        move = ui.get_player_input()
        if move is None:
            # User wants to quit
            if game.get_game_state() is not None:
                game._save_repo.save_game(game.get_game_state())
                ui.show_save_complete()
            break
        
        game.handle_move(move)
