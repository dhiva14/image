import re

# Dictionary of predefined responses
responses = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there, how can I assist you?",
    "how are you": "I'm just a bunch of code, but I'm doing great!",
    "your name": "I'm a simple Python chatbot!",
    "what do you serve": "We have coffee and tea.",
    "do you accept credit cards": "We accept most major credit cards, and PayPal.",
    "thank you": "You're welcome!",
    "bye": "Goodbye! Have a nice day!"
}

def preprocess(text):
    """Lowercase and remove unwanted characters"""
    return re.sub(r'[^\w\s]', '', text.lower())

def get_response(user_input):
    """Return the most appropriate response"""
    processed = preprocess(user_input)
    
    for key in responses:
        if key in processed:
            return responses[key]
    return "Sorry, I didn't understand that."

def chat():
    print("🤖 Let's chat! (type 'quit' to exit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Bot: 👋 Happy to help! Bye.")
            break
        response = get_response(user_input)
        print(f"Bot: {response}")

if __name__ == "__main__":
    chat()
