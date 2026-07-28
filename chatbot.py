print("============================================")
print("   Welcome to DecodeLabs AI Chatbot (P1)   ")
print("============================================")
print("Type 'exit' or 'bye' anytime to stop the chat.\n")

while True:
    user_input = input("You: ").lower().strip()
    
    if user_input in ["bye", "exit", "quit", "goodbye"]:
        print("Bot: Goodbye! Good luck with Project 1!")
        break
        
    elif user_input in ["hi", "hello", "hey", "aoa", "salam"]:
        print("Bot: Hello! How can I help you with your training today?")
        
    elif "project" in user_input or "decodelabs" in user_input or "decode labs" in user_input:
        print("Bot: This is Project 1 — Rule-Based AI Chatbot for DecodeLabs Batch 2026.")
        
    elif "who are you" in user_input or "your name" in user_input:
        print("Bot: I am a Rule-Based AI Chatbot built using Python control flow!")

    elif "python" in user_input:
        print("Bot: Python is the foundation language for Artificial Intelligence.")

    else:
        print("Bot: I'm not trained for this command yet. Try asking about 'project' or 'python'.")