import random

responses = {
    "normal": ["Yes, definitely", "Ask again later", "No chance"],
    "funny": ["The universe says maybe. Don't quote me.", "Ask your Wi-Fi router.", "Not today, superstar."],
    "motivational": ["Go for it!", "Keep working. You're getting closer.", "Believe in yourself and try."]
}

print("Magic 8-Ball")
print("Available categories: normal, funny, motivational")
print("Type 'quit' whenever you want to stop.")

while True:
    question = input("\nAsk a question: ").strip()

    if question.lower() == "quit":
        print("Thanks for playing!")
        break

    if question == "":
        print("Please enter a question.")
        continue

    category = input("Choose a category (press Enter for normal): ").strip().lower()

    if category == "":
        category = "normal"

    if category not in responses:
        print("That category is not available. Using normal answers.")
        category = "normal"

    answer = random.choice(responses[category])
    print("Magic 8-Ball:", answer)
