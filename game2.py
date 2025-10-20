def adventure_game():
    print("🧙 Welcome to the Adventure Game!")
    print("You are in a dark forest. You see two paths.")
    choice1 = input("Do you go left or right? ").lower()

    if choice1 == "left":
        print("You encounter a wild beast!")
        choice2 = input("Do you fight or run? ").lower()
        if choice2 == "fight":
            print("You bravely fight and win! You find treasure. 🎉")
        else:
            print("You run away safely, but miss the treasure. 😅")
    elif choice1 == "right":
        print("You find a peaceful village. You rest and live happily. 🏡")
    else:
        print("You wander off and get lost in the forest... 🌲")

if __name__ == "__main__":
    adventure_game()

