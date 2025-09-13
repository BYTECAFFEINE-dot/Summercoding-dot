import random
import string

# ─── Word List ────────────────────────────────────────────────────────────────
# You can add/remove words here.
words = [
    "python", "java", "kotlin", "javascript", "hangman",
    "computer", "algorithm", "function", "variable", "condition",
    "integer", "boolean", "dictionary", "iteration", "syntax",
    "exception", "recursion", "parameter", "argument", "string"
]


# ─── ASCII ART FOR LIVES ─────────────────────────────────────────────────────
Lives_visual_dict = {
    7: """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    6: """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    5: """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    4: """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    3: """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    2: """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    1: """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
    0: """
      +---+
      |   |
      X   |
     /|\\  |
     / \\  |
          |
    =========
    """
}


# ─── FUNCTION TO PICK A VALID WORD ───────────────────────────────────────────
def get_valid_word(word_list):
    """
    Randomly select one word from word_list that contains no spaces or underscores,
    then return it in uppercase.
    """
    word = random.choice(word_list)
    while " " in word or "_" in word:
        word = random.choice(word_list)
    return word.upper()


# ─── MAIN HANGMAN GAME FUNCTION ──────────────────────────────────────────────
def hangman():
    secret_word = get_valid_word(words)       # e.g. "PYTHON"
    word_letters = set(secret_word)           # unique letters to guess
    alphabet = set(string.ascii_uppercase)    # A–Z
    used_letters = set()                      # letters the user has guessed

    lives = 7

    print("\nWelcome to Hangman!")
    print(Lives_visual_dict[lives])
    print(f"Your word has {len(secret_word)} letters.\n")

    # ─── GAME LOOP ────────────────────────────────────────────────────────────
    while len(word_letters) > 0 and lives > 0:
        # 1) Show status
        print(f"You have {lives} lives left and you have used: ", 
              " ".join(sorted(used_letters)))

        # 2) Show current word with blanks
        word_display = [
            letter if letter in used_letters else "_" 
            for letter in secret_word
        ]
        print("Current word: ", " ".join(word_display))

        # 3) Ask for user input
        user_input = input("Guess a letter: ").upper()

        # 4) Validate input
        if len(user_input) != 1 or user_input not in alphabet:
            print("→ Invalid input. Enter a single A–Z letter.\n")
            continue

        # 5) Check if already guessed
        if user_input in used_letters:
            print(f"→ You already guessed '{user_input}'. Try a different one.\n")
            continue

        # 6) Record this guess
        used_letters.add(user_input)

        # 7) Correct guess?
        if user_input in word_letters:
            word_letters.remove(user_input)
            print(f"👍 Good job! '{user_input}' is in the word.\n")
        else:
            lives -= 1
            print(f"❌ Sorry, '{user_input}' is not in the word.")
            print(Lives_visual_dict[lives])
            print(f"You lost a life. {lives} {'life' if lives == 1 else 'lives'} remaining.\n")

    # ─── END OF GAME: WIN OR LOSE ───────────────────────────────────────────────
    if lives == 0:
        print(f"💀 You ran out of lives! The word was: {secret_word}")
    else:
        print(f"🎉 Congratulations! You guessed the word '{secret_word}' correctly!")


if __name__ == "__main__":
    hangman()
