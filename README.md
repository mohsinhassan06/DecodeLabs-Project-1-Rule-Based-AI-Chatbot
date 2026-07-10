# Project 1: Rule-Based AI Chatbot 🤖

**DecodeLabs Industrial Training Kit — Batch 2026**

## Goal
Create a simple rule-based chatbot that responds to predefined user inputs
using pure control flow and decision-making logic — no machine learning.

## Key Requirements (from Project 1 spec)
- [x] Handle greetings and exit commands
- [x] Use if-else logic for responses
- [x] Run in a continuous loop
- [x] Input sanitization (case & whitespace handling)
- [x] Knowledge base with 5+ intents
- [x] Fallback response for unrecognized input
- [x] Clean exit strategy

## Key Skills Demonstrated
Control flow, decision-making logic, dictionary-based lookup (`O(1)` vs a
linear `if-elif` ladder), and basic AI/chatbot architecture concepts.

## How It Works (IPO Model)
1. **Input** — raw text is captured in a `while True` loop.
2. **Process** — text is sanitized (`.lower().strip()`), then matched
   against a dictionary of known intents. Dynamic intents (like `time`
   or `joke`) are handled with explicit `if/elif`; everything else uses
   `RESPONSES.get(key, fallback)` for instant, safe lookup.
3. **Output** — the matched (or fallback) reply is printed, and the loop
   repeats until an exit command (`exit`, `quit`, `bye`, `goodbye`, `stop`)
   is received.

## Run It
```bash
python3 chatbot.py
```

## Example Session
```
DecoBot: Hello! I'm your rule-based assistant.
DecoBot: Type 'exit', 'quit', or 'bye' anytime to end our chat.

You: hello
DecoBot: Hi there! How can I help you today?
You: what is your name
DecoBot: I'm DecoBot, your friendly rule-based assistant.
You: joke
DecoBot: Why do programmers prefer dark mode? Because light attracts bugs.
You: exit
DecoBot: Goodbye! Have a great day. 👋
```

## Possible Extensions
- Expand the vocabulary / add synonyms for each intent
- Add nested conditions for multi-turn context (e.g. remembering the user's name)
- Give the bot a unique personality
- Swap the static dictionary for a semantic/vector lookup (bridge to Project 2)

---
*Built as part of the DecodeLabs AI Engineering internship, Project 1.*
