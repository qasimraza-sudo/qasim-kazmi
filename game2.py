import tkinter as tk

def adventure_game():
    def choose_path(choice):
        if choice == "left":
            text.set("You encounter a wild beast! Do you fight or run?")
            button_left.config(text="Fight", command=lambda: end("fight"))
            button_right.config(text="Run", command=lambda: end("run"))
        elif choice == "right":
            text.set("You find a peaceful village. You rest and live happily. 🏡")
            button_left.pack_forget()
            button_right.pack_forget()
        else:
            text.set("You wander off and get lost in the forest... 🌲")
            button_left.pack_forget()
            button_right.pack_forget()

    def end(action):
        if action == "fight":
            text.set("You bravely fight and win! You find treasure. 🎉")
        else:
            text.set("You run away safely, but miss the treasure. 😅")
        button_left.pack_forget()
        button_right.pack_forget()

    root = tk.Tk()
    root.title("Adventure Game")
    root.geometry("400x250")

    text = tk.StringVar()
    text.set("🧙 Welcome to the Adventure Game!\nYou are in a dark forest.\nYou see two paths.")

    label = tk.Label(root, textvariable=text, wraplength=350, justify="center", font=("Arial", 12))
    label.pack(pady=20)

    button_left = tk.Button(root, text="Left", width=12, command=lambda: choose_path("left"))
    button_right = tk.Button(root, text="Right", width=12, command=lambda: choose_path("right"))

    button_left.pack(side="left", expand=True, padx=20, pady=10)
    button_right.pack(side="right", expand=True, padx=20, pady=10)

    root.mainloop()

if __name__ == "__main__":
    adventure_game()
