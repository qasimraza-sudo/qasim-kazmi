# Simple Text-Based Chatbot

print("Hello! I'm ChatBot 🤖")
print("Type 'bye' to end the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("ChatBot: Hi there! How are you?")
    elif user_input == "how are you":
        print("ChatBot: I'm just a bunch of code, but I'm doing great!")
    elif user_input == "what is your name":
        print("ChatBot: I'm ChatBot, your virtual friend.")
    elif user_input == "bye":
        print("ChatBot: Goodbye! Have a great day 👋")
        break
    else:
        print("ChatBot: Sorry, I didn't understand that.")
