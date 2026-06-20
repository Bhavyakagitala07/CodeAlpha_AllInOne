import random
import os
import shutil

def hangman():
    words = ["python", "coding", "github", "laptop", "programming"]
    word = random.choice(words)
    guessed = []
    attempts = 6

    print("\n=== Hangman Game ===")

    while attempts > 0:
        display = ""

        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)

        if "_" not in display:
            print("You Won!")
            return

        guess = input("Enter a letter: ").lower()

        if guess in guessed:
            print("Already guessed!")
            continue

        guessed.append(guess)

        if guess not in word:
            attempts -= 1
            print("Wrong! Attempts left:", attempts)

    print("Game Over! Word was:", word)


def stock_tracker():
    stocks = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 330
    }

    total = 0

    print("\n=== Stock Portfolio Tracker ===")

    while True:
        stock = input("Enter stock symbol (or DONE): ").upper()

        if stock == "DONE":
            break

        if stock not in stocks:
            print("Stock not found!")
            continue

        qty = int(input("Enter quantity: "))
        total += stocks[stock] * qty

    print("Total Investment Value: $", total)


def file_automation():
    print("\n=== File Automation ===")

    source = input("Source folder path: ")
    destination = input("Destination folder path: ")

    if not os.path.exists(destination):
        os.makedirs(destination)

    count = 0

    for file in os.listdir(source):
        if file.endswith(".jpg"):
            shutil.move(
                os.path.join(source, file),
                os.path.join(destination, file)
            )
            count += 1

    print(f"{count} JPG files moved successfully!")


def chatbot():
    print("\n=== Simple Chatbot ===")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")
        elif user == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I don't understand.")


while True:
    print("\n===== CODEALPHA PROJECT =====")
    print("1. Hangman Game")
    print("2. Stock Portfolio Tracker")
    print("3. File Automation")
    print("4. Chatbot")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        hangman()
    elif choice == "2":
        stock_tracker()
    elif choice == "3":
        file_automation()
    elif choice == "4":
        chatbot()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")