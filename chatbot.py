# Rule-Based Chatbot - Internship Project
# Developer Pushpendra
#Codesoft


def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if "hello" in user_input or "hi" in user_input or "hlo" in user_input:
        return "Hello! How can I assist you today?"

    # Asking about chatbot
    elif "who are you" in user_input or "what are you" in user_input:
        return "I am a rule-based chatbot created using Python!"

    # About developer
    elif "your developer" in user_input or "who made you" in user_input:
        return "I was created by Pushpendra for his internship project."

    # Time related
    elif "time" in user_input:
        from datetime import datetime
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")

    # Date related
    elif "date" in user_input:
        from datetime import date
        return "Today's date is: " + str(date.today())

    # Goodbye
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day."

    # Default fallback
    else:
        return "Sorry, I don't understand that. Please try asking something else."


# Main Chat Loop
print("Chatbot: Hello! I am your internship project chatbot.")
while True:
    user_message = input("You: ")

    response = chatbot_response(user_message)
    print("Chatbot:", response)

    if "bye" in user_message.lower() or "exit" in user_message.lower():
        break
