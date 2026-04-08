#!/usr/bin/env python3
"""
Console-based Gomoku (Five in a Row) Game
Enhanced AI using Minimax with Alpha-Beta Pruning
"""


class Gomoku:
    """Gomoku game engine with AI opponent."""
    
    DEFAULT_SIZE = 15
    WIN_LENGTH = 5
    DIRECTIONS = [(-1, 0), (0, -1), (-1, -1), (-1, 1)]

    def __init__(self, size: int = 15) -> None:
        """Initialize 15x15 board with current player set to Black."""
        self.size = size
        self.board: list[list[int]] = [[0 for _ in range(size)] for _ in range(size)]
        self.current_player: int = 1  # 1=Black, 2=White
        self.move_history: list[tuple[int, int, int]] = []

    def display_board(self) -> None:
        """Display board with row numbers and column letters."""
        print("\n")
        
        for i in range(self.size):
            print(f"{i+1:2d} ", end="")
            for j in range(self.size):
                if self.board[i][j] == 0:
                    print(" .", end="")
                elif self.board[i][j] == 1:
                    print(" ●", end="")
                else:
                    print(" ○", end="")
            print()
        
        print("   ", end="")
        for j in range(self.size):
            print(f" {chr(65+j)}", end="")
        print()

    def is_valid_move(self, row: int, col: int) -> bool:
        """Check if move is within bounds and cell is empty."""
        return (0 <= row < self.size and
                0 <= col < self.size and
                self.board[row][col] == 0)

    def place_stone(self, row: int, col: int) -> bool:
        """Place stone at position if valid move."""
        if self.is_valid_move(row, col):
            self.board[row][col] = self.current_player
            self.move_history.append((row, col, self.current_player))
            return True
        return False

    def switch_player(self) -> None:
        """Switch turns between Black and White players."""
        self.current_player = 2 if self.current_player == 1 else 1

    def check_win_direction(self, row: int, col: int, player: int, dr: int, dc: int) -> bool:
        """Check win in a single direction by counting consecutive stones."""
        count: int = 0
        r, c = row, col
        while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
            count += 1
            r += dr
            c += dc
        r, c = row - dr, col - dc
        while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
            count += 1
            r -= dr
            c -= dc
        return count >= 5

    def check_win(self, row: int, col: int, player: int) -> bool:
        """Check if player has winning line at position."""
        for dr, dc in self.DIRECTIONS:
            if self.check_win_direction(row, col, player, dr, dc):
                return True
        return False

    def is_full(self) -> bool:
        """Check if board is completely filled."""
        return all(all(cell != 0 for cell in row) for row in self.board)

    def parse_input(self, input_str: str) -> tuple[int | None, int | None]:
        """Parse input string to row/col coordinates (e.g., 'A1' -> (0, 0))."""
        input_str = input_str.strip().upper()
        if len(input_str) < 2:
            return None, None
        col_char: str = input_str[0]
        row_num: str = input_str[1:]
        if not col_char.isalpha() or not row_num.isdigit():
            return None, None
        col: int = ord(col_char) - ord('A')
        row: int = int(row_num) - 1
        if not (0 <= col < self.size and 0 <= row < self.size):
            return None, None
        return row, col

    def count_consecutive(self, row: int, col: int, dr: int, dc: int, player: int) -> int:
        """Count consecutive stones in a direction."""
        count: int = 0
        r, c = row, col
        while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
            count += 1
            r += dr
            c += dc
        return count

    def count_opens(self, row: int, col: int, dr: int, dc: int) -> int:
        """Count open ends of a stone sequence."""
        count: int = 0
        r, c = row + dr, col + dc
        while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] != 0:
            r += dr
            c += dc
        if 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == 0:
            count += 1
        r, c = row - dr, col - dc
        while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] != 0:
            r -= dr
            c -= dc
        if 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == 0:
            count += 1
        return count

    def evaluate_position(self, row: int, col: int, player: int) -> int:
        """Evaluate score for AI based on consecutive stones and open ends."""
        WIN_SCORE = 100000
        FOUR_SCORE = 10000
        THREE_SCORE = 1000
        TWO_SCORE = 100
        ONE_SCORE = 10
        
        if not (0 <= row < self.size and 0 <= col < self.size):
            return -WIN_SCORE
        if self.board[row][col] != 0:
            return -WIN_SCORE
        
        score: int = 0
        
        for dr, dc in self.DIRECTIONS:
            count: int = self.count_consecutive(row, col, dr, dc, player)
            opens: int = self.count_opens(row, col, dr, dc)
            
            if count >= 5:
                score += WIN_SCORE
            elif count == 4:
                if opens == 2:
                    score += FOUR_SCORE
                elif opens == 1:
                    score += THREE_SCORE
            elif count == 3:
                if opens == 2:
                    score += THREE_SCORE
                elif opens == 1:
                    score += TWO_SCORE
            elif count == 2:
                if opens == 2:
                    score += TWO_SCORE
                elif opens == 1:
                    score += ONE_SCORE
            elif count == 1:
                if opens == 2:
                    score += ONE_SCORE
        
        return score

    def get_nearby_empty(self, row: int, col: int, dist: int = 2) -> list[tuple[int, int]]:
        """Get empty cells within distance of last move."""
        moves: list[tuple[int, int]] = []
        for r in range(max(0, row - dist), min(self.size, row + dist + 1)):
            for c in range(max(0, col - dist), min(self.size, col + dist + 1)):
                if self.board[r][c] == 0:
                    moves.append((r, c))
        return moves

    def check_immediate_win(self, player: int) -> tuple[int, int] | None:
        """Find winning move if exists."""
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == 0:
                    self.board[row][col] = player
                    if self.check_win(row, col, player):
                        self.board[row][col] = 0
                        return (row, col)
                    self.board[row][col] = 0
        return None

    def get_moves_nearby(self) -> list[tuple[int, int]]:
        """Get all nearby moves around existing stones."""
        moves: list[tuple[int, int]] = []
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] != 0:
                    nearby = self.get_nearby_empty(row, col, 2)
                    for n in nearby:
                        if n not in moves:
                            moves.append(n)
        
        if not moves:
            for i in range(3, self.size - 3):
                for j in range(3, self.size - 3):
                    moves.append((i, j))
        
        return moves

    def evaluate_all_moves(self) -> float:
        """Evaluate total score for all nearby moves (AI optimization)."""
        if not self.move_history:
            return 0.0
        
        last = self.move_history[-1]
        total_score: float = 0.0
        
        for row in range(max(0, last[0] - 2), min(self.size, last[0] + 3)):
            for col in range(max(0, last[1] - 2), min(self.size, last[1] + 3)):
                if self.board[row][col] == 0:
                    total_score += self.evaluate_position(row, col, self.current_player)
        return total_score

    def minimax(self, depth: int, alpha: float, beta: float, maximizing: bool) -> float:
        """Minimax algorithm with alpha-beta pruning for AI decision."""
        if depth == 0:
            return self.evaluate_all_moves()
        
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == 0:
                    p = self.current_player if maximizing else (2 if self.current_player == 1 else 1)
                    self.board[row][col] = p
                    if self.check_win(row, col, p):
                        self.board[row][col] = 0
                        return 1000000 if maximizing else -1000000
                    self.board[row][col] = 0
        
        if maximizing:
            best_score = float('-inf')
            moves = self.get_moves_nearby()
            
            for row, col in moves:
                self.board[row][col] = self.current_player
                score = self.minimax(depth - 1, alpha, beta, False)
                self.board[row][col] = 0
                best_score = max(best_score, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            
            return best_score
        else:
            best_score = float('inf')
            opp = 2 if self.current_player == 1 else 1
            moves = self.get_moves_nearby()
            
            for row, col in moves:
                self.board[row][col] = opp
                score = self.minimax(depth - 1, alpha, beta, True)
                self.board[row][col] = 0
                best_score = min(best_score, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
            
            return best_score

    def find_best_move(self) -> tuple[int, int] | None:
        """AI's move selection with immediate win/block detection."""
        if not self.move_history:
            return (self.size // 2, self.size // 2)
        
        last = self.move_history[-1]
        moves = self.get_nearby_empty(last[0], last[1], 2)
        
        win_move = self.check_immediate_win(self.current_player)
        if win_move:
            return win_move
        
        opp = 2 if self.current_player == 1 else 1
        block_move = self.check_immediate_win(opp)
        if block_move:
            return block_move
        
        best_move = None
        best_score = float('-inf')
        
        for row, col in moves:
            pos_score = self.evaluate_position(row, col, self.current_player)
            self.board[row][col] = self.current_player
            eval_score = self.minimax(2, float('-inf'), float('inf'), False)
            self.board[row][col] = 0
            
            if pos_score + eval_score > best_score:
                best_score = pos_score + eval_score
                best_move = (row, col)
        
        return best_move


def play_game() -> None:
    print("=" * 50)
    print("  Welcome to Gomoku (Five in a Row)!")
    print("=" * 50)
    print("\nRules:")
    print("- Players take turns placing stones on the board")
    print("- Black goes first, White goes second")
    print("- Winner is the one who gets 5 stones in a row")
    print("- Input format: Column + Row (e.g., A1, H8, O15)")
    print("- Columns: A-O, Rows: 1-15")
    print("=" * 50)
    
    game = Gomoku()
    
    while True:
        game.display_board()
        
        player_name: str = "Black" if game.current_player == 1 else "White"
        player_symbol: str = "●" if game.current_player == 1 else "○"
        
        while True:
            move_input: str = input(f"\n{player_name}'s turn ({player_symbol}): ").strip().lower()
            if move_input in ['quit', 'exit', 'q', 'e']:
                print("\nGame ended!")
                import sys
                sys.exit(0)
            result: tuple[int | None, int | None] = game.parse_input(move_input.upper())
            row = result[0]
            col = result[1]
            
            if row is None or col is None:
                print("Invalid input format! Use format like 'A1', 'H8', etc.")
                continue
            
            if not game.is_valid_move(row, col):
                print(f"Invalid move! Cell ({row+1},{chr(65+col)}) is out of bounds or already occupied.")
                continue
            
            break
        
        game.place_stone(row, col)
        
        if game.check_win(row, col, game.current_player):
            game.display_board()
            print("\n" + "=" * 50)
            print(f"{player_name} wins!")
            print("=" * 50)
            break
        
        if game.is_full():
            game.display_board()
            print("\n" + "=" * 50)
            print("The board is full! It's a draw!")
            print("=" * 50)
            break
        
        game.switch_player()
    
    while True:
        play_again: str = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            play_game()
            break
        elif play_again in ['no', 'n']:
            print("\nThanks for playing! Goodbye!")
            break
        else:
            print("Please enter 'yes' or 'no'.")


def play_vs_cpu() -> None:
    print("=" * 50)
    print("  Welcome to Gomoku vs AI!")
    print("=" * 50)
    print("\nRules:")
    print("- Black: Human player (goes first)")
    print("- White: AI player with Minimax algorithm")
    print("- Winner is the one who gets 5 stones in a row")
    print("- Input format: Column + Row (e.g., A1, H8, O15)")
    print("=" * 50)
    
    game = Gomoku()
    
    while True:
        game.display_board()
        
        while True:
            move_input: str = input("Your turn (●): ").strip().lower()
            if move_input in ['quit', 'exit', 'q', 'e']:
                print("\nGame ended!")
                import sys
                sys.exit(0)
            result: tuple[int | None, int | None] = game.parse_input(move_input.upper())
            row = result[0]
            col = result[1]
            
            if row is None or col is None:
                print("Invalid input format!")
                continue
            
            if not game.is_valid_move(row, col):
                print(f"Invalid move! Cell ({row+1},{chr(65+col)}) is out of bounds or occupied.")
                continue
            
            break
        
        game.place_stone(row, col)
        
        if game.check_win(row, col, 1):
            game.display_board()
            print("\nCongratulations! You win!")
            break
        
        if game.is_full():
            game.display_board()
            print("\nThe board is full! It's a draw!")
            break
        
        game.switch_player()
        
        game.display_board()
        print("\nAI's turn... thinking...")
        import time
        time.sleep(0.3)
        
        best_move = game.find_best_move()
        
        if best_move:
            row, col = best_move
            game.place_stone(row, col)
            print(f"AI plays at {chr(65+col)}{row+1}")
            
            if game.check_win(row, col, 2):
                game.display_board()
                print("\nThe AI wins! Better luck next time.")
                break
            
            if game.is_full():
                game.display_board()
                print("\nThe board is full! It's a draw!")
                break
        
        game.switch_player()
    
    while True:
        play_again: str = input("\nPlay again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            play_vs_cpu()
            return
        elif play_again in ['no', 'n']:
            print("\nThanks for playing! Goodbye!")
            return
        else:
            print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    print("\nSelect game mode:")
    print("1. Two Players (Local)")
    print("2. Human vs AI (Minimax)")
    
    while True:
        choice: str = input("\nEnter choice (1 or 2): ").strip()
        if choice == '1':
            play_game()
            break
        elif choice == '2':
            play_vs_cpu()
            break
        else:
            print("Please enter 1 or 2.")
            break
