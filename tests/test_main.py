from src.main import TicTacToe


def test_initial_board() -> None:
    game = TicTacToe()

    assert game.board == [" "] * 9
    assert game.current_player == "X"


def test_valid_move() -> None:
    game = TicTacToe()

    assert game.make_move(1) is True
    assert game.board[0] == "X"


def test_invalid_move() -> None:
    game = TicTacToe()

    game.make_move(1)

    assert game.make_move(1) is False
    assert game.make_move(0) is False
    assert game.make_move(10) is False


def test_switch_player() -> None:
    game = TicTacToe()

    game.switch_player()
    assert game.current_player == "O"

    game.switch_player()
    assert game.current_player == "X"


def test_horizontal_win() -> None:
    game = TicTacToe()

    game.board = [
        "X", "X", "X",
        " ", " ", " ",
        " ", " ", " ",
    ]

    assert game.check_winner() == "X"


def test_vertical_win() -> None:
    game = TicTacToe()

    game.board = [
        "O", " ", " ",
        "O", " ", " ",
        "O", " ", " ",
    ]

    assert game.check_winner() == "O"


def test_diagonal_win() -> None:
    game = TicTacToe()

    game.board = [
        "X", " ", " ",
        " ", "X", " ",
        " ", " ", "X",
    ]

    assert game.check_winner() == "X"


def test_draw() -> None:
    game = TicTacToe()

    game.board = [
        "X", "O", "X",
        "X", "O", "O",
        "O", "X", "X",
    ]

    assert game.is_draw() is True


def test_not_draw_when_winner_exists() -> None:
    game = TicTacToe()

    game.board = [
        "X", "X", "X",
        "O", "O", " ",
        " ", " ", " ",
    ]

    assert game.is_draw() is False