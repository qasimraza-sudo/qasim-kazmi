import tkinter as tk
import random

# --- main logic ---
def play(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    result = ""

    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
    else:
        result = "You lose!"

    result_label.config(
        text=f"You chose {user_choice}\nComputer chose {computer_choice}\n{result}"
    )

# --- GUI setup ---
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("300x300")

tk.Label(root, text="Choose one:", font=("Arial", 14)).pack(pady=10)

for choice in ["Rock", "Paper", "Scissors"]:
    tk.Button(root, text=choice, width=12, font=("Arial", 12),
              command=lambda c=choice: play(c)).pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12), pady=20)
result_label.pack()

root.mainloop()
