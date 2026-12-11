"""
Tic-Tac-Toe for two players, played in the terminal.
Player X goes first, and players take turns choosing a position from 1 to 9.
"""

WINNING_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def create_board():
    """Create a new empty board."""
    return [str(number) for number in range(1, 10)]


def display_board(board):
    """Print the board as a 3x3 grid."""
    print()
    for start in range(0, 9, 3):
        print(" " + " | ".join(board[start:start + 3]))
        if start < 6:
            print("---+---+---")
    print()


def is_free(board, index):
    """Check whether a cell has not been taken yet."""
    return board[index] not in ("X", "O")


def get_move(board, player):
    """Ask the player for a move until a valid one is entered."""
    while True:
        choice = input(f"Player {player}, choose a position (1-9): ").strip()

        if choice not in [str(number) for number in range(1, 10)]:
            print("Invalid input. Please type a number from 1 to 9.")
            continue

        index = int(choice) - 1

        if not is_free(board, index):
            print("That position is already taken. Try another one.")
            continue

        return index


def check_winner(board, player):
    """Return True if the player completed any winning line."""
    return any(
        all(board[index] == player for index in combination)
        for combination in WINNING_COMBINATIONS
    )


def check_draw(board):
    """Return True if there are no free cells left."""
    return not any(is_free(board, index) for index in range(9))


def switch_player(player):
    """Return the other player."""
    return "O" if player == "X" else "X"


def play_game():
    """Run a single match from start to finish."""
    board = create_board()
    current_player = "X"  # X always starts

    while True:
        display_board(board)

        move = get_move(board, current_player)
        board[move] = current_player

        if check_winner(board, current_player):
            display_board(board)
            print(f"Player {current_player} wins!")
            break

        if check_draw(board):
            display_board(board)
            print("It's a draw!")
            break

        current_player = switch_player(current_player)


def main():
    """Entry point: play matches until the players decide to stop."""
    print("Welcome to Tic-Tac-Toe!")

    while True:
        play_game()

        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()