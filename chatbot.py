print("🤖 Simple Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! Nice to meet you.")
    elif user == "how are you":
        print("Bot: I'm fine, thanks! How are you?")
    elif user == " i am also fine. what is your name":
        print("Bot: My name is CodeAlpha Bot.")
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I don't understand.")