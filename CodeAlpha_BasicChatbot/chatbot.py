def get_bot_response(user_message):
    # Normalize input so uppercase, extra spaces, and ending punctuation still match
    message = user_message.lower().strip().rstrip("?!.")

    if message in ("hello", "hi", "hey"):
        return "Hi! How can I help you today?"
    elif message in ("how are you", "how are you doing"):
        return "I'm fine, thanks! How are you?"
    elif message in ("what is your name", "who are you"):
        return "I am CodeBot, a simple rule-based chatbot built with Python."
    elif message in ("what can you do", "help"):
        return (
            "I can reply to greetings, answer basic questions about myself, "
            "respond to thanks, and say goodbye when you type 'bye' or 'exit'."
        )
    elif "thank" in message:
        return "You're welcome! Happy to help."
    elif message in ("bye", "goodbye", "exit"):
        return "Goodbye! Have a wonderful day."
    else:
        return (
            "I'm sorry, I didn't understand that. "
            "Try saying 'hello', asking 'how are you', or typing 'bye' to exit."
        )


def run_chatbot():
    print("========================================")
    print("   Welcome to CodeBot (Basic Chatbot)   ")
    print("========================================")
    print("Type 'bye' or 'exit' anytime to quit.\n")

    # Keep the conversation going until the user decides to exit
    while True:
        user_input = input("You: ")

        # Skip blank input and prompt the user to enter a message
        if user_input.strip() == "":
            print("Bot: Please type a message so we can chat!\n")
            continue

        bot_reply = get_bot_response(user_input)
        print(f"Bot: {bot_reply}\n")

        # Print the farewell message above before ending the loop
        if user_input.lower().strip().rstrip("?!.") in ("bye", "goodbye", "exit"):
            break


if __name__ == "__main__":
    run_chatbot()
