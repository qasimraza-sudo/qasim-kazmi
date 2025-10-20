import tkinter as tk
import random

def start_game():
    global number, attempts
    number = random.randint(1, 100)
    attempts = 0
    result_var.set("Guess a number between 1 and 100!")
    entry.delete(0, tk.END)

def check_guess():
    global attempts
    guess = entry.get()

    if not guess.isdigit():
        result_var.set("Please enter a valid number.")
        return

    guess = int(guess)
    attempts += 1

    if guess < number:
        result_var.set("Too low! Try again.")
    elif guess > number:
        result_var.set("Too high! Try again.")
    else:
        result_var.set(f"✅ Correct! You guessed it in {attempts} attempts.")
        entry.delete(0, tk.END)

# --- GUI setup ---
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("350x250")

tk.Label(root, text="🎯 Number Guessing Game", font=("Arial", 14, "bold")).pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12), justify="center")
entry.pack(pady=5)

tk.Button(root, text="Guess", command=check_guess, font=("Arial", 12)).pack(pady=5)
tk.Button(root, text="Restart Game", command=start_game, font=("Arial", 10)).pack(pady=5)

result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Arial", 12), wraplength=300, justify="center").pack(pady=10)

start_game()  # initialize game
root.mainloop()
