import random

responses = {
    "greeting": ["Hello! 👋", "Hi there!", "Hey! How can I help you?"],
    "how_are_you": ["I'm fine 😊", "Doing great!", "All good!"],
    "name": ["I am a chatbot 🤖", "You can call me ChatBot"],
    "bye": ["Goodbye! 👋", "See you soon!", "Take care!"],
    "default": ["Sorry, I didn't understand 🤔", "Please rephrase"]
}

def get_intent(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "greeting"
    elif "how are you" in user_input:
        return "how_are_you"
    elif "your name" in user_input:
        return "name"
    elif any(word in user_input for word in ["bye", "exit"]):
        return "bye"
    else:
        return "default"

def chatbot():
    print("ChatBot: Hello! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        intent = get_intent(user_input)
        print("ChatBot:", random.choice(responses[intent]))

        if intent == "bye":
            break

if __name__ == "__main__":
    chatbot()
