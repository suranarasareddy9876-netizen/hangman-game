import random

# List of 5 predefined words
words = ["python", "apple", "tiger", "hello", "school"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect attempts
attempts = 6

print("Welcome to Hangman Game!")

# Game loop
while attempts > 0:

    # Display the word with blanks
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts)

    # Check if the player won
    if "_" not in display:
        print("Congratulations! You won!")
        break

    # Get user input
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        attempts -= 1

# Check if the player lost
if attempts == 0:
    print("\nGame Over!")
    print("The correct word is:", word)
