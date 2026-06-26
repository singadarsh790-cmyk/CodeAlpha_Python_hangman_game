"""
Hangman Game
------------
Author: Adarsh Singh
CodeAlpha Python Programming Internship – Module 1, Task 1

A simple text-based Hangman game. The player guesses a secret word
one letter at a time. The game ends when the player either guesses
the full word or makes 6 incorrect guesses.

Concepts used: random, while loop, if-else, strings, lists
"""

import random

# A small list of predefined words to choose from
WORD_LIST = ["python", "hangman", "computer", "keyboard", "programming"]

MAX_WRONG_GUESSES = 6

# Simple ASCII art for each stage of being "hanged" (0 to 6 wrong guesses)
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """,
]


def choose_word():
    """Pick a random word from the word list."""
    return random.choice(WORD_LIST)


def display_progress(word, guessed_letters):
    """
    Show the word with guessed letters revealed and
    un-guessed letters shown as underscores.
    e.g. "p y t _ _ _"
    """
    display = [letter if letter in guessed_letters else "_" for letter in word]
    print(" ".join(display))


def play_hangman():
    word = choose_word()
    guessed_letters = []   # letters the player has guessed (correct or not)
    wrong_guesses = 0

    print("=== Welcome to Hangman! ===")
    print(f"Guess the word! You have {MAX_WRONG_GUESSES} incorrect guesses allowed.\n")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print(HANGMAN_STAGES[wrong_guesses])
        display_progress(word, guessed_letters)
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}\n")

        # Check for win
        if all(letter in guessed_letters for letter in word):
            print(f"🎉 Congratulations! You guessed the word: {word.upper()}")
            return

        guess = input("Guess a letter: ").strip().lower()

        # Basic input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    # If we exit the loop, the player has run out of guesses
    print(HANGMAN_STAGES[wrong_guesses])
    print(f"💀 Game over! You ran out of guesses. The word was: {word.upper()}")


def main():
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()  # blank line before next round


if __name__ == "__main__":
    main()