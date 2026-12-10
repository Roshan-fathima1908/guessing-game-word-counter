"""Project 02: Number Guessing Game & Word Counter (CLI)"""

import random
import string

LEVELS = {"1": ("Easy", 10, 8), "2": ("Medium", 50, 6), "3": ("Hard", 100, 5)}


def get_int(prompt, low, high):
    """Keep asking until the user enters an integer within [low, high]."""
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
            print(f"Please enter a number between {low} and {high}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def play_round(max_number, max_attempts):
    """Play one round. Returns the score earned (0 if lost)."""
    secret = random.randint(1, max_number)
    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts.")

    attempts = 0
    while attempts < max_attempts:
        guess = get_int(f"Attempt {attempts + 1}: ", 1, max_number)
        attempts += 1
        if guess == secret:
            score = (max_attempts - attempts + 1) * 10
            print(f"Correct! You got it in {attempts} attempt(s). Score: +{score}")
            return score
        print("Too low!" if guess < secret else "Too high!")

    print(f"Out of attempts. The number was {secret}.")
    return 0


def guessing_game():
    print("\nSelect difficulty:")
    for key, (name, high, tries) in LEVELS.items():
        print(f"  {key}) {name} (1-{high}, {tries} attempts)")
    choice = get_int("Choice: ", 1, 3)
    _, high, tries = LEVELS[str(choice)]

    total, rounds = 0, 0
    while True:
        total += play_round(high, tries)
        rounds += 1
        print(f"Total score: {total} over {rounds} round(s)")
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            break
    print("Thanks for playing!")


def clean_words(text):
    """Lowercase the text, strip punctuation, and split into words."""
    table = str.maketrans("", "", string.punctuation)
    return text.lower().translate(table).split()


def word_counter():
    filename = input("\nEnter text file name (e.g. sample.txt): ").strip()
    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return

    words = clean_words(text)
    if not words:
        print("The file has no words.")
        return

    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1

    print(f"\nTotal words: {len(words)}")
    print(f"Unique words: {len(freq)}")
    print(f"Lines: {len(text.splitlines())}")
    print("\nTop 5 most frequent words:")
    top = sorted(freq.items(), key=lambda item: item[1], reverse=True)[:5]
    for word, count in top:
        print(f"  {word}: {count}")


def main():
    print("=== Number Guessing Game & Word Counter ===")
    while True:
        print("\n1) Guessing game\n2) Word counter\n3) Quit")
        choice = get_int("Choose: ", 1, 3)
        if choice == 1:
            guessing_game()
        elif choice == 2:
            word_counter()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
