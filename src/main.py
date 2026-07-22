from typing import Literal, cast

Player = Literal["X", "O"]


class TicTacToe:
    """Represent a Tic-Tac-Toe game."""

    WINNING_COMBINATIONS = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    def __init__(self) -> None:
        self.board: list[str] = [" "] * 9
        self.current_player: Player = "X"

    def display_board(self) -> None:
        """Print the current game board."""

        print()

        for row in range(3):
            start = row * 3

            print(
                f" {self.board[start]} | "
                f"{self.board[start + 1]} | "
                f"{self.board[start + 2]}"
            )

            if row < 2:
                print("---+---+---")

        print()

    def display_position_guide(self) -> None:
        """Print the available board positions."""

        print("Position guide:")
        print(" 1 | 2 | 3")
        print("---+---+---")
        print(" 4 | 5 | 6")
        print("---+---+---")
        print(" 7 | 8 | 9")
        print()

    def switch_player(self) -> None:
        """Switch the active player."""

        self.current_player = (
            "O" if self.current_player == "X" else "X"
        )

    def make_move(self, position: int) -> bool:
        """Place the current player's symbol on the board."""

        if position < 1 or position > 9:
            return False

        board_index = position - 1

        if self.board[board_index] != " ":
            return False

        self.board[board_index] = self.current_player
        return True

    def check_winner(self) -> Player | None:
        """Return the winning player, or None if there is no winner."""

        for first, second, third in self.WINNING_COMBINATIONS:
            symbol = self.board[first]

            if (
                symbol != " "
                and symbol == self.board[second]
                and symbol == self.board[third]
            ):
                return cast(Player, symbol)

        return None

    def is_draw(self) -> bool:
        """Return True when the board is full without a winner."""

        return (
            " " not in self.board
            and self.check_winner() is None
        )


def get_position(player: Player) -> int:
    """Prompt the current player for a valid numeric position."""

    while True:
        user_input = input(
            f"Player {player}, choose a position (1-9): "
        ).strip()

        try:
            return int(user_input)
        except ValueError:
            print("Please enter a valid number.\n")


def main() -> None:
    """Run the command-line Tic-Tac-Toe game."""

    game = TicTacToe()

    print("--- Tic-Tac-Toe ---\n")
    game.display_position_guide()

    while True:
        game.display_board()

        position = get_position(game.current_player)

        if not game.make_move(position):
            print(
                "Invalid move. Choose an empty position "
                "between 1 and 9.\n"
            )
            continue

        winner = game.check_winner()

        if winner is not None:
            game.display_board()
            print(f"Player {winner} wins!")
            break

        if game.is_draw():
            game.display_board()
            print("It's a draw!")
            break

        game.switch_player()


if __name__ == "__main__":
    main()