def chatbot():
    print("Welcome! I am a basic chatbot. Type 'bye' to exit.")
    
    while True:
        # Get input from user and convert to lowercase for easy matching
        user_input = input("You: ").lower().strip()
        
        # Rule-based replies using if-elif
        if user_input == "hello":
            print("Chatbot: Hi!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: I am not sure how to respond to that. Try saying 'hello', 'how are you', or 'bye'.")

if __name__ == "__main__":
    chatbot()