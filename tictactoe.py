def display_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    # Rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def check_draw(board):
    for row in board:
        if " " in row:
            return False
    return True


while True:
    board = [[" " for _ in range(3)] for _ in range(3)]

    current_player = "X"

    while True:
        display_board(board)

        print(f"Player {current_player}'s Turn")

        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))

        if board[row][col] != " ":
            print("Cell already occupied! Try again.")
            continue

        board[row][col] = current_player

        if check_winner(board, current_player):
            display_board(board)
            print(f"🎉 Player {current_player} Wins!")
            break

        if check_draw(board):
            display_board(board)
            print("Game Draw!")
            break

        # Switch player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    play_again = input("Play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thanks for playing!")
        break