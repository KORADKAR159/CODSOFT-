print("🤖 Chatbot: Hello! I am your assistant. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("🤖 Chatbot: Hello! How can I help you?")
    
    elif "your name" in user_input:
        print("🤖 Chatbot: My name is CodSoft Bot.")
    
    elif "how are you" in user_input:
        print("🤖 Chatbot: I'm fine, thank you! What about you?")
    
    elif "help" in user_input:
        print("🤖 Chatbot: I can answer basic questions related to this AI codsoft internship.")
    
    elif "internship" in user_input:
        print("🤖 Chatbot: This is an AI internship by CodSoft.")
    
    elif user_input == "bye":
        print("🤖 Chatbot: Goodbye! Have a nice day 😊")
        break
    
    else:
        print("🤖 Chatbot: Sorry, I did not understand that.")