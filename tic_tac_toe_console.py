# Enhanced Console-Based Tic-Tac-Toe Game

def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def is_draw(board):
    return " " not in board

def play_game():
    # Get player names
    player1 = input("Enter name for Player 1 (X): ").strip()
    player2 = input("Enter name for Player 2 (O): ").strip()

    if not player1:
        player1 = "Player 1"
    if not player2:
        player2 = "Player 2"

    players = {"X": player1, "O": player2}

    while True:
        board = [" " for _ in range(9)]
        current_player = "X"

        print(f"\n{player1} is X")
        print(f"{player2} is O")

        while True:
            print_board(board)

            try:
                move = int(input(f"{players[current_player]} ({current_player}), choose position (1-9): ")) - 1

                if move < 0 or move > 8:
                    print("Please enter a number between 1 and 9.")
                    continue

                if board[move] == " ":
                    board[move] = current_player

                    if check_winner(board, current_player):
                        print_board(board)
                        print(f"🎉 {players[current_player]} wins!")
                        break

                    if is_draw(board):
                        print_board(board)
                        print("It's a draw!")
                        break

                    current_player = "O" if current_player == "X" else "X"
                else:
                    print("Position already taken. Try again.")

            except ValueError:
                print("Invalid input. Enter a number from 1 to 9.")

        # Play again option
        replay = input("Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("Thanks for playing!")
            break

# Start the game
play_game()
