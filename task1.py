import random

# Predefined list of 5 words
word_list = ["apple", "train", "cloud", "pizza", "chair"]

# Choose a random word
secret_word = random.choice(word_list)
guessed_letters = []
tries_left = 6

# Create a display with underscores
display_word = ["_" for _ in secret_word]

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect attempts.\n")

# Main loop
while tries_left > 0 and "_" in display_word:
    print("Word:", " ".join(display_word))
    print("Guessed letters:", " ".join(guessed_letters))
    print("Tries left:", tries_left)
    
    guess = input("Enter a letter: ").lower()

    # Validate input
    if not guess.isalpha() or len(guess) != 1:
        print("❗ Please enter a single letter.\n")
        continue

    if guess in guessed_letters and guess not in secret_word:
        print("⚠️ You've already guessed that incorrect letter.\n")
        continue

    if guess in guessed_letters and guess in display_word:
        print("⚠️ You've already revealed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct guess!\n")
        for i, letter in enumerate(secret_word):
            if letter == guess:
                display_word[i] = guess
    else:
        print("❌ Incorrect guess.\n")
        tries_left -= 1

# Game over
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("💀 Game Over! The word was:", secret_word)
