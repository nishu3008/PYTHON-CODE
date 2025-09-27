# Career Guidance Chatbot - Command Line Version

def get_career_suggestion(user_input):
    user_input = user_input.lower()

    if "code" in user_input or "programming" in user_input or "logic" in user_input:
        return "You might enjoy Software Development or Web Development!"
    elif "design" in user_input or "creative" in user_input or "art" in user_input:
        return "You could explore UI/UX Design or Graphic Design."
    elif "data" in user_input or "math" in user_input or "numbers" in user_input:
        return "Maybe you're suited for Data Science or Analytics."
    elif "ai" in user_input or "machine learning" in user_input:
        return "AI and ML Engineering might be your path!"
    elif "hardware" in user_input or "electronics" in user_input:
        return "Consider careers like Embedded Systems or Robotics."
    elif "network" in user_input or "security" in user_input:
        return "Cybersecurity or Network Engineering could be a fit."
    elif "manage" in user_input or "leader" in user_input:
        return "Project Management or Business Analysis might suit you."
    else:
        return "I'm not sure yet. Try telling me more about what you enjoy."

def career_chatbot():
    print("👩‍💻 Welcome to the Career Guidance Chatbot!")
    print("Type what you love or are confused about, and I’ll help you choose a career.")
    print("Type 'exit' to end the chat.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: All the best! Keep exploring your passions. 🚀")
            break

        response = get_career_suggestion(user_input)
        print("Chatbot:", response)
        print()  # Just to add spacing

# Run the chatbot
if __name__ == "__main__":
    career_chatbot()