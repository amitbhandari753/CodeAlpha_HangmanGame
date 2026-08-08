"""
Hangman Game (Console Based)
-----------------------------
Author  : CodeAlpha Python Internship
Purpose : A classic word-guessing game where the player has a limited
          number of wrong guesses to figure out a randomly chosen word.

How it works:
    1. The program randomly picks a word from a predefined word bank.
    2. The player guesses one letter at a time.
    3. Correct letters are revealed in their position in the word.
    4. Wrong letters reduce the player's remaining attempts.
    5. The game ends when the player either guesses the full word
       (WIN) or runs out of attempts (LOSE).
    6. The player can choose to play again at the end.
"""

import random

# ---------------------------------------------------------------------------
# CONSTANTS
# ---------------------------------------------------------------------------

# A word bank of 20+ words used for the game. Feel free to add more words.
WORD_BANK = [
    "python", "developer", "hangman", "programming", "computer",
    "keyboard", "internship", "algorithm", "function", "variable",
    "database", "network", "software", "hardware", "internet",
    "developer", "language", "compiler", "debugging", "recursion",
    "dictionary", "exception", "interface", "framework", "structure",
]

MAX_WRONG_GUESSES = 6  # Maximum number of incorrect guesses allowed

# ASCII art for each stage of the hangman (0 to 6 wrong guesses).
# This gives the player a visual representation of their remaining attempts.
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def choose_random_word(word_list: list[str]) -> str:
    """
    Randomly selects a word from the given word list.

    Args:
        word_list (list[str]): The pool of words to choose from.

    Returns:
        str: A randomly chosen word (converted to lowercase for consistency).
    """
    return random.choice(word_list).lower()


def display_word_progress(word: str, guessed_letters: set[str]) -> str:
    """
    Builds a string showing the current progress of the guessed word.
    Correctly guessed letters are shown; everything else is an underscore.

    Args:
        word (str): The secret word.
        guessed_letters (set[str]): Letters the player has guessed so far.

    Returns:
        str: A spaced-out representation, e.g. "p _ t h _ n"
    """
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def get_player_guess(guessed_letters: set[str]) -> str:
    """
    Prompts the player for a single-letter guess and validates the input.
    Keeps asking until a valid, new letter is entered.

    Validation rules:
        - Must be a single alphabetic character.
        - Must not have been guessed before (prevents duplicate guesses).

    Args:
        guessed_letters (set[str]): Letters already guessed.

    Returns:
        str: A valid, new lowercase letter guessed by the player.
    """
    while True:
        guess = input("Guess a letter: ").strip().lower()

        # Validation: must be exactly one alphabet character
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter (a-z).")
            continue

        # Validation: prevent duplicate guesses
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        return guess


def play_single_round() -> None:
    """
    Runs one complete round of Hangman:
        - Picks a word
        - Loops until the player wins or loses
        - Prints the final result
    """
    secret_word = choose_random_word(WORD_BANK)
    guessed_letters: set[str] = set()   # All letters guessed (correct + wrong)
    wrong_guesses = 0

    print("\n" + "=" * 50)
    print("Welcome to HANGMAN!")
    print(f"The word has {len(secret_word)} letters. You have "
          f"{MAX_WRONG_GUESSES} wrong guesses allowed.")
    print("=" * 50)

    while True:
        print(HANGMAN_STAGES[wrong_guesses])
        print("Word: ", display_word_progress(secret_word, guessed_letters))
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) or "None")
        print(f"Wrong guesses remaining: {MAX_WRONG_GUESSES - wrong_guesses}")

        # Check win condition: every letter of the word has been guessed
        if all(letter in guessed_letters for letter in secret_word):
            print("\n🎉 Congratulations! You WIN! The word was:", secret_word)
            break

        # Check lose condition: too many wrong guesses
        if wrong_guesses >= MAX_WRONG_GUESSES:
            print(HANGMAN_STAGES[wrong_guesses])
            print(f"\n💀 Game Over! You LOSE! The word was: {secret_word}")
            break

        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")


def main() -> None:
    """
    Entry point of the program.
    Repeatedly runs Hangman rounds until the player chooses to stop.
    """
    while True:
        play_single_round()

        # Ask the player if they want another round; validate the input.
        play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if play_again != "y":
            print("Thanks for playing Hangman. Goodbye! 👋")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Gracefully handle Ctrl+C so the program doesn't crash with a traceback
        print("\n\nGame interrupted. Goodbye!")
