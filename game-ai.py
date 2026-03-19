import arcade
import copy

SCREEN_WIDTH = 450
SCREEN_HEIGHT = 500
SCREEN_TITLE = "Tic Tac Toe: Human vs Minimax AI"

ROW_COUNT = 3
COLUMN_COUNT = 3
WIDTH = 100
HEIGHT = 100
MARGIN = 10

class TicTacToe(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.WHITE_SMOKE)
        
        # 0 = Empty, 1 = Player (X), 2 = AI (O)
        self.board = [[0 for _ in range(COLUMN_COUNT)] for _ in range(ROW_COUNT)]
        self.game_over = False
        self.winner = None

    def on_draw(self):
        arcade.start_render()
        
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):
                x = (MARGIN + WIDTH) * column + MARGIN + WIDTH // 2
                y = (MARGIN + HEIGHT) * row + MARGIN + HEIGHT // 2
                
                color = arcade.color.LIGHT_GRAY
                arcade.draw_rectangle_filled(x, y, WIDTH, HEIGHT, color)

                if self.board[row][column] == 1:
                    arcade.draw_text("X", x - 20, y - 30, arcade.color.BLUE, 50, bold=True)
                elif self.board[row][column] == 2:
                    arcade.draw_text("O", x - 25, y - 30, arcade.color.RED, 50, bold=True)

        if self.game_over:
            msg = "Draw!" if self.winner == "Draw" else f"{self.winner} Wins!"
            arcade.draw_text(msg, SCREEN_WIDTH // 2 - 50, 460, arcade.color.BLACK, 20, bold=True)
        else:
            arcade.draw_text("Your Turn (X)", 20, 460, arcade.color.BLUE, 16)

    def on_mouse_press(self, x, y, button, modifiers):
        if self.game_over:
            self.board = [[0 for _ in range(COLUMN_COUNT)] for _ in range(ROW_COUNT)]
            self.game_over = False
            self.winner = None
            return

        column = int(x // (WIDTH + MARGIN))
        row = int(y // (HEIGHT + MARGIN))

        if row < ROW_COUNT and column < COLUMN_COUNT:
            if self.board[row][column] == 0:
                self.board[row][column] = 1
                
                if not self.check_status():
                    self.ai_move()
                    self.check_status()

    def check_status(self):
        winner = self.get_winner(self.board)
        if winner:
            self.game_over = True
            self.winner = "Player" if winner == 1 else "AI"
            return True
        if not self.get_empty_cells(self.board):
            self.game_over = True
            self.winner = "Draw"
            return True
        return False

    def get_winner(self, board):
        for i in range(3):
            if board[i][0] == board[i][1] == board[i][2] != 0: return board[i][0]
            if board[0][i] == board[1][i] == board[2][i] != 0: return board[0][i]
        if board[0][0] == board[1][1] == board[2][2] != 0: return board[0][0]
        if board[0][2] == board[1][1] == board[2][0] != 0: return board[0][2]
        return None

    def get_empty_cells(self, board):
        return [(r, c) for r in range(3) for c in range(3) if board[r][c] == 0]

    def ai_move(self):
        best_score = -float('inf')
        best_move = None
        
        for row, col in self.get_empty_cells(self.board):
            self.board[row][col] = 2
            score = self.minimax(self.board, 0, False)
            self.board[row][col] = 0
            if score > best_score:
                best_score = score
                best_move = (row, col)
        
        if best_move:
            self.board[best_move[0]][best_move[1]] = 2

    def minimax(self, board, depth, is_maximizing):
        res = self.get_winner(board)
        if res == 2: return 10 - depth  # AI wins
        if res == 1: return depth - 10  # Player wins
        if not self.get_empty_cells(board): return 0 # Draw

        if is_maximizing:
            best_score = -float('inf')
            for r, c in self.get_empty_cells(board):
                board[r][c] = 2
                score = self.minimax(board, depth + 1, False)
                board[r][c] = 0
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for r, c in self.get_empty_cells(board):
                board[r][c] = 1
                score = self.minimax(board, depth + 1, True)
                board[r][c] = 0
                best_score = min(score, best_score)
            return best_score

if __name__ == "__main__":
    game = TicTacToe()
    arcade.run()