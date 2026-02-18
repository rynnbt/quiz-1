import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Tic-Tac-Toe")
window.configure(bg="white")

# -------- Center Window --------
window_width = 400
window_height = 400

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

window.geometry(f"{window_width}x{window_height}+{x}+{y}")
window.resizable(False, False)

# -------- Game Variables --------
current_player = "X"
board = [" " for _ in range(9)]
buttons = []

def check_winner(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def is_draw():
    return " " not in board

def button_click(index):
    global current_player

    if board[index] == " ":
        board[index] = current_player
        buttons[index]["text"] = current_player
        
        if current_player == "X":
            buttons[index]["fg"] = "blue"
        else:
            buttons[index]["fg"] = "red"

        if check_winner(current_player):
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
        elif is_draw():
            messagebox.showinfo("Game Over", "It's a draw!")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"

def reset_game():
    global current_player, board
    current_player = "X"
    board = [" " for _ in range(9)]
    for button in buttons:
        button["text"] = " "
        button["fg"] = "black"

# -------- Create Buttons --------
for i in range(9):
    button = tk.Button(
        window,
        text=" ",
        font=("Arial", 40, "bold"),
        width=4,
        height=2,
        bg="white",
        activebackground="white",
        relief="solid",
        bd=1,
        highlightthickness=0,
        command=lambda i=i: button_click(i)
    )
    button.grid(row=i//3, column=i%3, sticky="nsew", padx=2, pady=2)
    buttons.append(button)

# Make grid expand evenly
for i in range(3):
    window.grid_rowconfigure(i, weight=1)
    window.grid_columnconfigure(i, weight=1)

window.mainloop()
