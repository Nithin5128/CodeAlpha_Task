def simple_chatbot():
    print("Bot: Hello! I am a simple bot. Type 'quit' to exit.")
    while True:
        user_input = input("You: ").strip().lower()
        if user_input == "quit":
            print("Bot: Goodbye!")
            break
        if user_input == "hello" or user_input == "hi":
            print("Bot: Hi there!")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "bye" or user_input == "goodbye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I only know 'hello', 'how are you', and 'bye'.")
if __name__ == "__main__":
    simple_chatbot()