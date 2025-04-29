def chatbot():
    print("🤖 Student Support Chatbot")
    print("Type 'exit' to end the chat.\n")

    while True:
        user_input = input("👤 You: ").lower()

        if "course" in user_input and "available" in user_input:
            print("🤖 Bot: The available courses are: B.Tech, B.Sc, B.Com, MBA, and MCA.")
        elif "schedule" in user_input or "timetable" in user_input:
            print("🤖 Bot: Classes run from 9:00 AM to 4:00 PM, Monday to Friday.")
        elif "location" in user_input or "university" in user_input:
            print("🤖 Bot: The university is located at ABC Road, XYZ City.")
        elif user_input in ["exit", "quit", "bye"]:
            print("🤖 Bot: Goodbye! Have a great day 😊")
            break
        else:
            print("🤖 Bot: I'm sorry, I didn't understand that. Please ask about courses, schedule, or location.")

# Run the chatbot
chatbot()

