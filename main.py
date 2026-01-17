"""
CLI Rule-Based Chatbot
A simple terminal chatbot using dictionaries and conditionals.
"""

# Intent mapping: user inputs → intent categories
INTENTS = {
    'greeting': ['hello', 'hi', 'hey', 'sup'],
    'help': ['help', 'commands', 'what can you do'],
    'exit': ['bye', 'exit', 'quit', 'goodbye']
}

# Responses for each intent
RESPONSES = {
    'greeting': "Hey! I'm your CLI chatbot. Type 'help' to see what I can do.",
    'help': """
Available commands:
  - hello/hi     : Get a greeting
  - help         : Show this message
  - bye/exit     : Exit the chatbot
    """,
    'exit': "Goodbye! Come back when you need me.",
    'fallback': "Sorry, I didn't understand that. Type 'help' to see available commands."
}


def get_intent(user_input):
    """
    Match user input to an intent.
    Returns intent name or None if no match.
    """
    normalized = user_input.lower().strip()
    
    for intent, triggers in INTENTS.items():
        if normalized in triggers:
            return intent
    
    return None


def chatbot():
    """Main chatbot loop."""
    print("=" * 50)
    print("🤖 CLI CHATBOT ACTIVATED")
    print("=" * 50)
    print("Type 'help' for commands or 'bye' to exit.\n")
    
    while True:
        user_input = input("You: ")
        
        # Get intent from user input
        intent = get_intent(user_input)
        
        # Handle exit
        if intent == 'exit':
            print(f"Bot: {RESPONSES['exit']}")
            break
        
        # Respond based on intent
        if intent:
            print(f"Bot: {RESPONSES[intent]}")
        else:
            print(f"Bot: {RESPONSES['fallback']}")
        
        print()  # Blank line for readability


if __name__ == "__main__":
    chatbot()