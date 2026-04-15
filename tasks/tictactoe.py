from enum import Enum

import sfml.graphics as graphics
import sfml.window as window

GRID_SIZE = 3
CELL_SIZE = 100
WINDOW_SIZE = GRID_SIZE * CELL_SIZE


class Player(Enum):
    NONE = 0
    X = 1
    O = 2


class TicTacToe:
    def __init__(self) -> None:
        self.window = graphics.RenderWindow(
            window.VideoMode(WINDOW_SIZE, WINDOW_SIZE), "Tic-Tac-Toe"
        )
        self.window.set_framerate_limit(60)

        self.current_player = Player.X
        self.winner = Player.NONE
        self.game_over = False
        self.board = [[Player.NONE for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

    def run(self) -> None:
        while self.window.is_open:
            self.handle_events()
            self.update_game_state()
            self.render()

    def handle_events(self) -> None:
        for event in self.window.events:
            if isinstance(event, window.ClosedEvent):
                self.window.close()
                continue

            if isinstance(event, window.MouseButtonPressedEvent):
                self.handle_click(event)

    def handle_click(self, event: window.MouseButtonPressedEvent) -> None:
        if self.game_over:
            return

        if event.button != window.Button.LEFT:
            return

        y = int(event.position.y)
        x = int(event.position.x)

        # Ignore clicks that land on or very near the grid borders.
        if (
            (96 <= x <= 104)
            or (196 <= x <= 204)
            or (96 <= y <= 104)
            or (196 <= y <= 204)
        ):
            return

        row = y // CELL_SIZE
        col = x // CELL_SIZE

        if not (0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE):
            return

        if self.board[row][col] != Player.NONE:
            return

        self.board[row][col] = self.current_player
        self.current_player = Player.O if self.current_player == Player.X else Player.X

    def update_game_state(self) -> None:
        if self.game_over:
            return

        winner = self.find_winner()
        if winner != Player.NONE:
            self.game_over = True
            self.winner = winner
            print(f"Player {winner.name} wins!")
            return

        if self.is_draw():
            self.game_over = True
            print("It's a draw!")

    def render(self) -> None:
        self.window.clear(graphics.Color(245, 245, 245))
        self.draw_grid()
        self.draw_marks()
        self.window.display()

    def draw_grid(self) -> None:
        for i in range(1, GRID_SIZE):
            h_line = graphics.RectangleShape()
            h_line.size = (WINDOW_SIZE, 4)
            h_line.fill_color = graphics.Color.BLACK
            h_line.position = (0, i * CELL_SIZE)
            self.window.draw(h_line)

            v_line = graphics.RectangleShape()
            v_line.size = (4, WINDOW_SIZE)
            v_line.fill_color = graphics.Color.BLACK
            v_line.position = (i * CELL_SIZE, 0)
            self.window.draw(v_line)

    def draw_marks(self) -> None:
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                if self.board[row][col] == Player.X:
                    self.draw_x(row, col)
                elif self.board[row][col] == Player.O:
                    self.draw_o(row, col)

    def draw_x(self, row: int, col: int) -> None:
        center_x = col * CELL_SIZE + CELL_SIZE / 2
        center_y = row * CELL_SIZE + CELL_SIZE / 2

        for angle in (45, -45):
            stroke = graphics.RectangleShape()
            stroke.size = (70, 8)
            stroke.origin = (35, 4)
            stroke.position = (center_x, center_y)
            stroke.rotation = angle
            stroke.fill_color = graphics.Color(220, 70, 70)
            self.window.draw(stroke)

    def draw_o(self, row: int, col: int) -> None:
        circle = graphics.CircleShape(34)
        circle.position = (col * CELL_SIZE + 16, row * CELL_SIZE + 16)
        circle.fill_color = graphics.Color.TRANSPARENT
        circle.outline_thickness = 6
        circle.outline_color = graphics.Color(70, 100, 220)
        self.window.draw(circle)

    def find_winner(self) -> Player:
        for i in range(GRID_SIZE):
            if (
                self.board[i][0] != Player.NONE
                and self.board[i][0] == self.board[i][1] == self.board[i][2]
            ):
                return self.board[i][0]

            if (
                self.board[0][i] != Player.NONE
                and self.board[0][i] == self.board[1][i] == self.board[2][i]
            ):
                return self.board[0][i]

        if (
            self.board[0][0] != Player.NONE
            and self.board[0][0] == self.board[1][1] == self.board[2][2]
        ):
            return self.board[0][0]

        if (
            self.board[0][2] != Player.NONE
            and self.board[0][2] == self.board[1][1] == self.board[2][0]
        ):
            return self.board[0][2]

        return Player.NONE

    def is_draw(self) -> bool:
        return all(cell != Player.NONE for row in self.board for cell in row)


if __name__ == "__main__":
    TicTacToe().run()
