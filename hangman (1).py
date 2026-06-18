# ============================================================
#  Hangman Game
#  Author  : [Your Name]
#  Date    : May 2026
#  Task    : Task 1 – Internship Project (B.Tech)
# ============================================================

import random

# ----------------------------------------------------------
# 1. Word bank (5 predefined words)
# ----------------------------------------------------------
WORD_LIST = ["python", "laptop", "bridge", "market", "jungle"]

# ----------------------------------------------------------
# 2. Hangman ASCII art stages (0 = fresh gallows, 6 = full)
# ----------------------------------------------------------
HANGMAN_STAGES = [
    # Stage 0 – no wrong guesses yet
    """
   +---+
   |   |
       |
       |
       |
       |
=========
""",
    # Stage 1
    """
   +---+
   |   |
   O   |
       |
       |
       |
=========
""",
    # Stage 2
    """
   +---+
   |   |
   O   |
   |   |
       |
       |
=========
""",
    # Stage 3
    """
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========
""",
    # Stage 4
    """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
=========
""",
    # Stage 5
    """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
=========
""",
    # Stage 6 – game over
    """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========
""",
]

# ----------------------------------------------------------
# 3. Helper functions
# ----------------------------------------------------------

def choose_word():
    """Pick a random word from the word bank."""
    return random.choice(WORD_LIST)


def display_word(secret_word, guessed_letters):
    """Return the word with un-guessed letters replaced by underscores."""
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )


def display_status(wrong_count, guessed_letters, secret_word):
    """Print the current game state to the console."""
    print(HANGMAN_STAGES[wrong_count])
    print(f"  Word  : {display_word(secret_word, guessed_letters)}")
    print(f"  Wrong guesses left : {6 - wrong_count}")
    if guessed_letters:
        print(f"  Letters tried      : {', '.join(sorted(guessed_letters))}")
    print()


def get_valid_guess(guessed_letters):
    """Keep asking until the player enters a fresh single letter."""
    while True:
        guess = input("  Enter a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("  ⚠  Please enter a single alphabetic letter.\n")
        elif guess in guessed_letters:
            print(f"  ⚠  You already tried '{guess}'. Pick another.\n")
        else:
            return guess


# ----------------------------------------------------------
# 4. Main game loop
# ----------------------------------------------------------

def play_hangman():
    print("\n" + "=" * 40)
    print("        W E L C O M E   T O")
    print("          H A N G M A N !")
    print("=" * 40)
    print("  Guess the hidden word one letter")
    print("  at a time. You have 6 wrong guesses.")
    print("=" * 40 + "\n")

    secret_word    = choose_word()
    guessed_letters = set()
    wrong_count     = 0
    max_wrong       = 6

    # ---- game loop ----
    while wrong_count < max_wrong:
        display_status(wrong_count, guessed_letters, secret_word)

        # Check win condition
        if all(letter in guessed_letters for letter in secret_word):
            print("  🎉 Yeahhhh Congratulations! You guessed the word:", secret_word.upper())
            break

        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"\n  ✔  Nice! '{guess}' is in the word.\n")
        else:
            wrong_count += 1
            remaining = max_wrong - wrong_count
            if remaining > 0:
                print(f"\n  ✘  Wrong! '{guess}' is not in the word."
                      f"  ({remaining} guess(es) left)\n")

    else:
        # Loop exhausted → player lost
        print(HANGMAN_STAGES[6])
        print("  💀  Game over! The word was:", secret_word.upper())

    # ---- play again? ----
    print()
    again = input("  Play again? (y / n): ").strip().lower()
    if again == "y":
        play_hangman()
    else:
        print("\n  Thanks for playing Hangman! Goodbye.\n")


# ----------------------------------------------------------
# 5. Entry point
# ----------------------------------------------------------
if __name__ == "__main__":
    play_hangman()
