import random

# Predefined words
words = ["python", "computer", "programming", "developer", "software"]

# Random word select
word = random.choice(words)

# Game variables
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time!")
print("You have 6 wrong guesses.\n")

# Main game loop
while wrong_guesses < max_wrong_guesses:

    # Display current word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)

    # Check if word is completely guessed
    if all(letter in guessed_letters for letter in word):
        print("\n🎉 Congratulations! You Win!")
        print("The word was:", word)
        break

    # Get user's guess
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    # Add guess
    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("✅ Correct guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong guess!")
        print("Remaining attempts:", max_wrong_guesses - wrong_guesses)

# Game over
if wrong_guesses == max_wrong_guesses:
    print("\n💀 Game Over!")
    print("The correct word was:", word)

print("\nThank you for playing!")