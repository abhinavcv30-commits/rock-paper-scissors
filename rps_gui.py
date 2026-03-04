import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

player_score = 0
computer_score = 0

def play(user_choice):
    global player_score, computer_score

    computer_choice = random.choice(choices)

    player_entry.delete(0, tk.END)
    player_entry.insert(0, user_choice)

    computer_entry.delete(0, tk.END)
    computer_entry.insert(0, computer_choice)

    if user_choice == computer_choice:
        result_label.config(text="It's a Tie!", fg="#f1c40f")

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):

        player_score += 1
        result_label.config(text="You Win!", fg="#2ecc71")

    else:
        computer_score += 1
        result_label.config(text="Computer Wins!", fg="#e74c3c")

    score_label.config(text=f"Player: {player_score}   Computer: {computer_score}")


def reset_game():
    global player_score, computer_score

    player_score = 0
    computer_score = 0

    player_entry.delete(0, tk.END)
    computer_entry.delete(0, tk.END)

    score_label.config(text="Player: 0   Computer: 0")
    result_label.config(text="Make your move!", fg="white")


root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x500")
root.config(bg="#0f172a")

title = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Helvetica", 24, "bold"),
    bg="#0f172a",
    fg="white"
)
title.pack(pady=20)

score_label = tk.Label(
    root,
    text="Player: 0   Computer: 0",
    font=("Helvetica", 14, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
score_label.pack(pady=5)

frame = tk.Frame(root, bg="#1e293b", padx=20, pady=20)
frame.pack(pady=15)

tk.Label(
    frame,
    text="Player Choice",
    font=("Arial", 12, "bold"),
    bg="#1e293b",
    fg="white"
).grid(row=0, column=0, padx=25)

tk.Label(
    frame,
    text="Computer Choice",
    font=("Arial", 12, "bold"),
    bg="#1e293b",
    fg="white"
).grid(row=0, column=1, padx=25)

player_entry = tk.Entry(frame, font=("Arial", 12), justify="center", width=15)
player_entry.grid(row=1, column=0, pady=10)

computer_entry = tk.Entry(frame, font=("Arial", 12), justify="center", width=15)
computer_entry.grid(row=1, column=1, pady=10)

button_frame = tk.Frame(root, bg="#0f172a")
button_frame.pack(pady=30)

rock_btn = tk.Button(
    button_frame,
    text="🪨 Rock",
    font=("Arial", 14, "bold"),
    width=10,
    bg="#22c55e",
    fg="white",
    command=lambda: play("Rock")
)
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(
    button_frame,
    text="📄 Paper",
    font=("Arial", 14, "bold"),
    width=10,
    bg="#3b82f6",
    fg="white",
    command=lambda: play("Paper")
)
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(
    button_frame,
    text="✂ Scissors",
    font=("Arial", 14, "bold"),
    width=10,
    bg="#ef4444",
    fg="white",
    command=lambda: play("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=10)

result_label = tk.Label(
    root,
    text="Make your move!",
    font=("Helvetica", 16, "bold"),
    bg="#0f172a",
    fg="white"
)
result_label.pack(pady=20)

reset_btn = tk.Button(
    root,
    text="Reset Game",
    font=("Arial", 12, "bold"),
    bg="#f59e0b",
    fg="white",
    width=15,
    command=reset_game
)
reset_btn.pack(pady=10)

root.mainloop()