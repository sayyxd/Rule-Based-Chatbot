import json
import random
import re
import string

def load_intents(filepath="intents.json"):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)

def preprocess_text(text):
    """Basic NLP preprocessing: lowercase and remove punctuation."""
    text = text.lower().strip()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text

def get_response(user_input, data):
    cleaned_input = preprocess_text(user_input)

    # Check each intent's regex patterns
    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            if re.search(pattern, cleaned_input):
                return random.choice(intent["responses"]), intent["tag"]

    # Return a fallback response if no pattern matches
    return random.choice(data["fallbacks"]), "fallback"

def run_chatbot():
    data = load_intents()
    print("🤖 Bot: Hi! I'm a rule-based assistant. Type 'quit' or 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        if not user_input.strip():
            continue

        response, tag = get_response(user_input, data)
        print(f"🤖 Bot: {response}\n")

        if tag == "goodbye":
            break

if __name__ == "__main__":
    run_chatbot()
