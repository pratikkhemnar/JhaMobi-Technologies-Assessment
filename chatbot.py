import random
import re
import json
import datetime

# Simple intent-based chatbot

intents = [
    {
        "tag": "greeting",
        "patterns": ["hello", "hi", "hey", "good morning", "good evening", "what's up", "howdy"],
        "responses": [
            "Hey! How can I help you today?",
            "Hello there! What's on your mind?",
            "Hi! Ask me anything."
        ]
    },
    {
        "tag": "farewell",
        "patterns": ["bye", "goodbye", "see you", "take care", "later", "exit", "quit"],
        "responses": [
            "Goodbye! Have a great day!",
            "See you later!",
            "Take care, bye!"
        ]
    },
    {
        "tag": "thanks",
        "patterns": ["thanks", "thank you", "appreciate it", "helpful", "great help"],
        "responses": [
            "You're welcome!",
            "Happy to help!",
            "No problem at all!"
        ]
    },
    {
        "tag": "name",
        "patterns": ["what is your name", "who are you", "your name", "what should i call you"],
        "responses": [
            "I'm ChatBot — a simple AI assistant built in Python.",
            "You can call me ChatBot! I'm here to help.",
        ]
    },
    {
        "tag": "age",
        "patterns": ["how old are you", "your age", "when were you born", "when were you created"],
        "responses": [
            "I was just created recently! Age is relative for code, haha.",
            "I'm brand new — fresh out of the editor!"
        ]
    },
    {
        "tag": "time",
        "patterns": ["what time is it", "current time", "tell me the time", "what's the time"],
        "responses": ["__TIME__"]  # handled dynamically below
    },
    {
        "tag": "date",
        "patterns": ["what is today's date", "today's date", "what day is it", "current date"],
        "responses": ["__DATE__"]
    },
    {
        "tag": "weather",
        "patterns": ["weather", "temperature", "how's the weather", "is it raining"],
        "responses": [
            "I can't check live weather yet, but you can try weather.com or Google!",
            "I don't have real-time weather data, sorry. Try a weather app!"
        ]
    },
    {
        "tag": "about",
        "patterns": ["what can you do", "your features", "how do you work", "capabilities"],
        "responses": [
            "I can answer general questions, tell you the time/date, have small talk, and more!",
            "Right now I handle basic conversations — greetings, time, date, FAQs, etc."
        ]
    },
    {
        "tag": "joke",
        "patterns": ["tell me a joke", "say something funny", "make me laugh", "joke"],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
            "Why was the math book sad? It had too many problems.",
            "I told a joke about Python once. No one got it — it was too interpreted."
        ]
    },
    {
        "tag": "help",
        "patterns": ["help", "i need help", "assist me", "support"],
        "responses": [
            "Sure! You can ask me about the time, date, jokes, or just have a chat.",
            "I'm here to help! Try asking: 'What time is it?' or 'Tell me a joke'."
        ]
    },
    {
        "tag": "unknown",
        "patterns": [],
        "responses": [
            "Hmm, I'm not sure about that one. Try rephrasing?",
            "I didn't quite get that. Could you ask differently?",
            "That's a bit beyond me right now, but I'm learning!"
        ]
    }
]


def preprocess(text):
    """Lowercase and remove punctuation for cleaner matching."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return text


def classify_intent(user_input):
    """
    Simple keyword matching to classify which intent the user message belongs to.
    Returns the matched intent tag.
    """
    processed = preprocess(user_input)

    for intent in intents:
        if intent["tag"] == "unknown":
            continue
        for pattern in intent["patterns"]:
            # Check if the pattern appears anywhere in the user's input
            if pattern in processed:
                return intent["tag"]

    return "unknown"


def get_response(tag):
    """Pick a random response from the matched intent."""
    for intent in intents:
        if intent["tag"] == tag:
            response = random.choice(intent["responses"])

            # Dynamic responses
            if response == "__TIME__":
                now = datetime.datetime.now().strftime("%I:%M %p")
                return f"The current time is {now}."
            elif response == "__DATE__":
                today = datetime.datetime.now().strftime("%A, %B %d, %Y")
                return f"Today is {today}."

            return response

    return "I'm not sure how to respond to that."


def chat():
    """Main chat loop."""
    print("=" * 45)
    print("       Welcome to ChatBot 🤖")
    print("   Type 'quit' or 'bye' to exit")
    print("=" * 45)
    print()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            # Exit conditions
            if user_input.lower() in ["quit", "exit", "q"]:
                print("ChatBot: Goodbye! Have a nice day!")
                break

            # Classify and respond
            tag = classify_intent(user_input)
            response = get_response(tag)
            print(f"ChatBot: {response}\n")

        except KeyboardInterrupt:
            print("\nChatBot: Goodbye!")
            break


if __name__ == "__main__":
    chat()
