import random

# Options available
options = ["rock", "paper", "scissors"]

print("Welcome to Rock, Paper, Scissors!")
print("Enter your choice (rock, paper, scissors). Type 'quit' to exit.")

while True:
    user_choice = input("Your move: ").lower()

    if user_choice == "quit":
        print("Thanks for playing! Goodbye.")
        break

    if user_choice not in options:
        print("Invalid choice. Please enter rock, paper, or scissors.")
        continue

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("You lose!")
    print()  # Blank line for spacing