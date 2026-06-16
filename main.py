# Enhanced Rule-Based Chatbot

print("=" * 50)
print("      Welcome to the Rule-Based Chatbot")
print("Type 'bye' to exit the chatbot.")
print("=" * 50)

while True:
    user_input = input("\nYou: ").lower().strip()

    # Greetings
    if user_input in ["hi", "hello", "hey", "good morning", "good evening"]:
        print("Bot: Hello! Nice to meet you. How can I help you?")

    # Name
    elif "your name" in user_input:
        print("Bot: My name is ChatBot. I am a simple rule-based assistant.")

    # How are you
    elif "how are you" in user_input:
        print("Bot: I'm doing great! Thanks for asking.")

    # Help
    elif "help" in user_input:
        print("Bot: I can respond to greetings, simple questions, and farewells.")

    # Creator
    elif "who created you" in user_input:
        print("Bot: I was created using Python and conditional statements.")

    # Hobby
    elif "hobby" in user_input or "what do you do" in user_input:
        print("Bot: I enjoy answering questions and chatting with users!")

    # Thank you
    elif user_input in ["thanks", "thank you"]:
        print("Bot: You're welcome! Happy to help.")

    # Age
    elif "how old are you" in user_input:
        print("Bot: I don't have an age because I'm a computer program.")

    # Favorite color
    elif "favorite color" in user_input:
        print("Bot: I like blue because it reminds me of technology.")

    # Weather
    elif "weather" in user_input:
        print("Bot: I cannot check live weather, but I hope it's pleasant where you are.")

    # Study advice
    elif "study" in user_input:
        print("Bot: Make a timetable, stay consistent, and practice regularly.")

    # Farewell
    elif user_input in ["bye", "goodbye", "see you", "exit"]:
        print("Bot: Goodbye! Have a wonderful day.")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see what I can do.")