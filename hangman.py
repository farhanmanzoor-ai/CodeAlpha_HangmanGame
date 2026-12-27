import random

# List of predefined words
words = ["apple","amazon","nvidia","techfi","proton","openai","chatgpt","gemini"]

# Randomly selects a word
secret_word = random.choice(words)

# Game Variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("===WELCOME TO HANGMAN GAME===")


while incorrect_guesses < max_attempts:

    # display the current word
    display_word = ""

    for letter in secret_word:

        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_"

    print("\nword:",display_word)
    print("incorrect guesses:",incorrect_guesses)
    print("remaining attempts:",max_attempts - incorrect_guesses)

    # Check whether the player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\n congratulations! you guessed the word:",secret_word)
        break

    # take user input    
    guess = input("guess a letter:").lower()

    # Validate input
    if len(guess) != 1 or  not guess.isalpha():
        print("please enter a single alphabet.")
        continue

    
    guessed_letters.append(guess)

    # Check the repeated guesses
    if guess in secret_word:
        print("correct guess!")
    else:
        incorrect_guesses += 1
        print("wrong guess!")

else:
    print("\n GAME OVER!")
    print("The correct word was:", secret_word)
    print("bettter luck next time")

print("\n THANKS FOR PLAYING!")
