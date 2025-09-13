def get_response(user_input):
    """
    Return a predefined response based on user input.
    """
    # Normalize input
    message = user_input.strip().lower()

    # Rule-based replies
    if message == "hello" or message == "hi":
        return "Hi!"
    elif message == "how are you" or message == "how are you?":
        return "I'm fine, thanks!"
    elif message == "bye" or message == "goodbye":
        return "Goodbye!"
    else:
        return "I don't understand."


def chat():
    """
    Main loop: continuously prompt the user and print the chatbot's response.
    Type 'exit' to end the chat.
    """
    print("Welcome to the simple rule-based chatbot!")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == 'exit':
            print("Chatbot: See you later!")
            break

        response = get_response(user_input)
        print(f"Chatbot: {response}")


if __name__ == "__main__":
    chat()