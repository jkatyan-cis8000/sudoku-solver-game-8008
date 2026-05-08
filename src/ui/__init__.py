"""UI layer for Sudoku game - Command Line Interface."""

from src.types import Grid, PlayerMove
from src.config import EASY, MEDIUM, HARD, EXPERT
from src.utils import format_grid


class CommandLineUI:
    """CLI interface for the Sudoku game."""
    
    def show_welcome(self) -> None:
        """Display welcome message."""
        print("=" * 50)
        print("       SUDOKU PUZZLE GAME")
        print("=" * 50)
        print("Fill the 9x9 grid so each row, column, and 3x3")
        print("subgrid contains digits 1-9 exactly once.")
        print()
    
    def show_grid(self, grid: Grid) -> None:
        """Display the current grid state."""
        print()
        print(format_grid(grid))
        print()
    
    def show_mistake(self) -> None:
        """Notify user of a mistake."""
        print("⚠️  That move creates a conflict! Mistake recorded.")
        print()
    
    def show_victory(self, mistakes: int) -> None:
        """Notify user of winning the game."""
        print("=" * 50)
        print("🎉 CONGRATULATIONS! You solved the puzzle!")
        print(f"Total mistakes: {mistakes}")
        print("=" * 50)
        print()
    
    def select_difficulty(self) -> str:
        """Prompt user to select difficulty."""
        print("Select difficulty:")
        print("  1. Easy")
        print("  2. Medium")
        print("  3. Hard")
        print("  4. Expert")
        print()
        
        while True:
            choice = input("Enter choice (1-4): ").strip()
            if choice == "1":
                return EASY
            elif choice == "2":
                return MEDIUM
            elif choice == "3":
                return HARD
            elif choice == "4":
                return EXPERT
            print("Invalid choice. Please enter 1-4.")
    
    def get_player_input(self) -> PlayerMove | None:
        """Get a move from the player."""
        print("Commands:")
        print("  Enter move as: row col value (e.g., '1 2 5')")
        print("  Enter 'q' to quit")
        print("  Enter 's' to save")
        print()
        
        user_input = input("Enter your move: ").strip().lower()
        
        if user_input == "q":
            return None
        
        if user_input == "s":
            print("Game saved!")
            print()
            return self.get_player_input()
        
        parts = user_input.split()
        if len(parts) != 3:
            print("Invalid format. Use: row col value")
            print()
            return self.get_player_input()
        
        try:
            row = int(parts[0])
            col = int(parts[1])
            value = int(parts[2])
            
            # Validate range
            if not (0 <= row < 9 and 0 <= col < 9 and 1 <= value <= 9):
                print("Invalid values. Row/col: 0-8, Value: 1-9")
                print()
                return self.get_player_input()
            
            return PlayerMove(row=row, column=col, value=value)
        except ValueError:
            print("Please enter valid numbers.")
            print()
            return self.get_player_input()
    
    def ask_continue_saved(self) -> bool:
        """Ask if user wants to continue their saved game."""
        response = input("Found saved game. Continue? (y/n): ").strip().lower()
        return response in ("y", "yes")
    
    def show_save_complete(self) -> None:
        """Confirm save was completed."""
        print("Game saved. Thanks for playing!")
