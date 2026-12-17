# Registration Assistant - AI-SS-001 - DAS017316
# Student: Maneesha Bolla
import re

def preprocess(text):
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9 @.]', '', text)
    return text

def get_intent(text):
    text = preprocess(text)
    if any(w in text for w in ["hi", "hello", "hey"]):
        return "greeting"
    if any(w in text for w in ["fee", "fees", "cost", "price"]):
        return "ask_fee"
    if any(w in text for w in ["register", "join", "admission"]):
        return "register"
    if "bye" in text or "exit" in text:
        return "bye"
    return "unknown"

def extract_email(text):
    m = re.search(r"[^@\s]+@[^@\s]+\.[^@\s]+", text)
    return m.group(0) if m else None

def extract_phone(text):
    m = re.search(r"\b\d{10}\b", text)
    return m.group(0) if m else None

print("Bot: Hello! I am Registration Assistant.")
print("Bot: Type 'register' to start, or ask about fees.\n")

name = email = phone = program = ""

while True:
    user = input("You: ")
    intent = get_intent(user)

    if intent == "greeting":
        print("Bot: Hello! How can I help you? Type 'register' to start.")
    elif intent == "ask_fee":
        print("Bot: This internship is FREE!")
    elif intent == "bye":
        print("Bot: Bye! Good luck!")
        break
    elif intent == "register" or name == "":
        if not name:
            name = input("Bot: What is your full name? ")
            print(f"Bot: Nice to meet you, {name}!")
        if not email:
            while True:
                e = input("Bot: What is your email? ")
                if extract_email(e):
                    email = extract_email(e)
                    print("Bot: Email valid")
                    break
                else:
                    print("Bot: Invalid email, try again.")
        if not phone:
            while True:
                p = input("Bot: What is your 10-digit phone? ")
                if extract_phone(p):
                    phone = extract_phone(p)
                    break
                else:
                    print("Bot: Invalid phone, try again.")
        if not program:
            print("Bot: Programs: 1. AI & Deep Learning 2. Data Science 3. Web Development")
            program = input("Bot: Which program? ")
        print("\n--- Registration Summary ---")
        print(f"Name: {name}\nEmail: {email}\nPhone: {phone}\nProgram: {program}")
        confirm = input("Bot: Confirm? (yes/no): ")
        if confirm.lower() == "yes":
            print(f"\nBot: Thank you {name}! Registration for {program} Confirmed")
            break
        else:
            name = email = phone = program = ""
            print("Bot: Okay, let's restart.")
    else:
        print("Bot: Type 'register' to start or ask about fees.")
