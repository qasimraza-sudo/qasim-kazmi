import tkinter as tk
import random

# ------------------- Game Logic -------------------
class AdventureGame:
    def __init__(self, update_text, update_buttons, update_stats):
        self.update_text = update_text
        self.update_buttons = update_buttons
        self.update_stats = update_stats
        self.health = 100
        self.gold = 0
        self.state = "start"
        self.start_game()

    def start_game(self):
        self.update_text("🏕️ Welcome to *The Lost Kingdom*!\nYour quest is to find the treasure of Eldoria.")
        self.update_buttons(["Enter the Forest 🌲", "Climb the Mountains 🏔️"], [self.forest_path, self.mountain_path])
        self.update_stats(self.health, self.gold)

    def forest_path(self):
        self.state = "forest"
        self.update_text("🌲 You enter a dark forest. Suddenly, a Goblin attacks!")
        self.update_buttons(["Fight ⚔️", "Run 🏃"], [lambda: self.fight("Goblin"), self.run_away])

    def mountain_path(self):
        self.state = "mountain"
        self.update_text("🏔️ You climb the snowy mountain. You spot a distant temple...")
        self.update_buttons(["Enter Temple ⛩️", "Rest Outside 💤"], [self.temple_path, self.sleep_outside])

    def fight(self, enemy):
        enemy_health = random.randint(20, 50)
        while enemy_health > 0 and self.health > 0:
            dmg = random.randint(5, 15)
            enemy_dmg = random.randint(3, 12)
            enemy_health -= dmg
            self.health -= enemy_dmg if enemy_health > 0 else 0
            if self.health <= 0:
                self.update_text(f"💀 The {enemy} defeated you!\nGame Over.")
                self.update_buttons(["Restart 🔁"], [self.start_game])
                self.update_stats(0, self.gold)
                return
        self.gold += random.randint(10, 40)
        self.health += 10
        self.update_stats(self.health, self.gold)
        self.update_text(f"🏆 You defeated the {enemy}!\nYou found some gold and gained strength.")
        if self.state == "forest":
            self.after_forest_battle()
        elif self.state == "mountain":
            self.after_mountain_battle()

    def run_away(self):
        self.update_text("😰 You ran away safely, but lost your courage...")
        self.update_buttons(["Continue deeper 🌲", "Go back 🔙"], [self.after_forest_battle, self.start_game])

    def after_forest_battle(self):
        self.update_text("You find a glowing river. 💧")
        self.update_buttons(["Drink Water 💦", "Keep Moving 🚶"], [self.drink_water, self.cave_path])

    def drink_water(self):
        self.health += 20
        self.update_stats(self.health, self.gold)
        self.update_text("💧 The magical water heals you! (+20 HP)")
        self.update_buttons(["Enter Cave 🕳️"], [self.cave_path])

    def cave_path(self):
        self.update_text("You enter a dark cave... A Troll blocks your way!")
        self.update_buttons(["Fight Troll ⚔️", "Run Away 🏃"], [lambda: self.fight("Cave Troll"), self.game_over_pit])

    def game_over_pit(self):
        self.update_text("You try to run... but fall into a hidden pit. 💀 Game Over.")
        self.update_buttons(["Restart 🔁"], [self.start_game])

    def after_mountain_battle(self):
        self.update_text("Inside the temple, a giant Ice Dragon awakens! ❄️")
        self.update_buttons(["Fight Dragon 🐉", "Run 🏃"], [lambda: self.fight("Ice Dragon"), self.freeze_game])

    def temple_path(self):
        self.update_text("You step into the ancient temple... it's silent and cold.")
        self.update_buttons(["Look Around 👀", "Leave 🏃"], [self.after_mountain_battle, self.freeze_game])

    def sleep_outside(self):
        self.update_text("You fall asleep... but an avalanche buries you! ❄️ Game Over.")
        self.update_buttons(["Restart 🔁"], [self.start_game])

    def freeze_game(self):
        self.update_text("The cold overwhelms you... You freeze to death. 💀 Game Over.")
        self.update_buttons(["Restart 🔁"], [self.start_game])

# ------------------- GUI Setup -------------------
root = tk.Tk()
root.title("🗺️ The Lost Kingdom - Adventure Game")
root.geometry("600x500")
root.config(bg="#1e1e2e")

# Text box
story_text = tk.Label(root, text="", wraplength=550, bg="#1e1e2e", fg="white", justify="left", font=("Arial", 12))
story_text.pack(pady=20)

# Stats
stats_label = tk.Label(root, text="", bg="#1e1e2e", fg="#00ff99", font=("Consolas", 11, "bold"))
stats_label.pack()

# Buttons frame
button_frame = tk.Frame(root, bg="#1e1e2e")
button_frame.pack(pady=20)

def update_text(text):
    story_text.config(text=text)

def update_stats(health, gold):
    stats_label.config(text=f"❤️ Health: {health}    💰 Gold: {gold}")

def update_buttons(options, commands):
    for widget in button_frame.winfo_children():
        widget.destroy()
    for text, cmd in zip(options, commands):
        tk.Button(button_frame, text=text, command=cmd, width=25, bg="#333", fg="white",
                  font=("Arial", 11), relief="raised", cursor="hand2").pack(pady=5)

# Start the game
game = AdventureGame(update_text, update_buttons, update_stats)

root.mainloop()
