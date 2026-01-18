import random

board = [" " for _ in range(9)]

def print_board():
    print()
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")
    print()

def check_winner(player):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in win_combos:
        if all(board[i] == player for i in combo):
            return True
    return False

def available_moves():
    return [i for i, spot in enumerate(board) if spot == " "]

def player_move():
    move = int(input("Enter your move (1-9): ")) - 1
    if board[move] == " ":
        board[move] = "X"
    else:
        print("Invalid move! Try again.")
        player_move()

def ai_move():
    move = random.choice(available_moves())
    board[move] = "O"

def game():
    print("Welcome to Tic Tac Toe AI!")
    print("You are X, AI is O")
    print_board()

    while True:
        player_move()
        print_board()

        if check_winner("X"):
            print("🎉 You win!")
            break

        if not available_moves():
            print("It's a tie!")
            break

        ai_move()
        print("AI played:")
        print_board()

        if check_winner("O"):
            print("😎 AI wins!")
            break

game()