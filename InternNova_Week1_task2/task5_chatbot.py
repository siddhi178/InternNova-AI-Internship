while True:
    user_input = input("You: ").lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        print("Bot: Hello! Welcome.\n")

    elif user_input in ["how are you", "how are you?"]:
        print("Bot: I'm fine. How can I assist you today?\n")

    elif user_input in ["what is your name", "who are you"]:
        print("Bot: I am a Rule-Based AI Chatbot created in Python for InternNova Week 1.\n")

    elif user_input in ["what is ai", "define ai"]:
        print("Bot: Artificial Intelligence (AI) is the simulation of human intelligence in machines.\n")

    elif user_input == "help":
        print("Bot: You can ask me: 'hello', 'how are you', 'what is your name', 'what is ai', or type 'bye' to exit.\n")

    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break

    else:
        print("Bot: Sorry, I didn't understand that. Type 'help' to see supported commands.\n")