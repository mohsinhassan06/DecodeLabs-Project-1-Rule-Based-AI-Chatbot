import random
from datetime import datetime

BOT_NAME = "DecoBot"

RESPONSES = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Great to see you.",
    "hey": "Hey! What's up?",
    "how are you": "I'm just a set of rules, but I'm running smoothly! And you?",
    "what is your name": f"I'm {BOT_NAME}, your friendly rule-based assistant.",
    "who are you": f"I'm {BOT_NAME}, built at DecodeLabs as Project 1: the Rule-Based AI Chatbot.",
    "help": "I can chat about greetings, tell you the time, or just talk. Try 'time' or 'joke'.",
    "time": None,
    "joke": None,
    "thanks": "You're welcome!",
    "thank you": "Anytime! Happy to help.",
}

EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye", "stop"}

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break, and it said no problem — it froze.",
    "There are 10 types of people: those who understand binary and those who don't.",
]

FALLBACK_RESPONSE = "I do not understand that yet. Could you rephrase it?"


def sanitize(raw_input: str) -> str:
    return raw_input.lower().strip()


def get_response(clean_input: str) -> str:
    if clean_input == "time":
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}."
    elif clean_input == "joke":
        return random.choice(JOKES)
    else:
        return RESPONSES.get(clean_input, FALLBACK_RESPONSE)


def run_chatbot():
    print(f"{BOT_NAME}: Hello! I'm your rule-based assistant.")
    print(f"{BOT_NAME}: Type 'exit', 'quit', or 'bye' anytime to end our chat.\n")

    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        if clean_input in EXIT_COMMANDS:
            print(f"{BOT_NAME}: Goodbye! Have a great day. 👋")
            break

        if not clean_input:
            print(f"{BOT_NAME}: Say something, I'm listening!")
            continue

        reply = get_response(clean_input)
        print(f"{BOT_NAME}: {reply}")


if __name__ == "__main__":
    run_chatbot()