# Henry Johnston
# CIS256 Spring 2026
# Exercise Assignment 4

# Main block of code.
def main():
    # Title.
    print()
    print("***** HANGMAN *****")
    print()

    # List of words that are available to guess.
    word_list = [
        "blue",
        "easter",
        "calendar",
        "desk",
        "advantage",
        "wonder",
        "animal",
        "ocean",
        "wilderness",
        "granite",
        "flamingo"
    ]

    # Importing the random module to select any word from the list randomly.
    import random
    word_to_guess = random.choice(word_list)

    # Initializing blanks and length of the randomly selected word.
    blanks = ""
    word_len = len(word_to_guess)

    # For loop iterates the word length with blank spaces '_'.
    for i in range(word_len):
        blanks = blanks + " _"
    print(f"Word to guess: {blanks}")

    # User input.
    user_input = input("Guess a letter from the word: ").lower()

    # Initalizing a list of correctly guessed letters.
    letters_guessed = []

    # Initializing a string that fills in blanks with correctly guessed letters.
    your_word = ""

    # For loop iterates through the word to guess.
    for letter in word_to_guess:
        # Adds a letter from the word to guess if it matches with user input.
        # Adds the user input to the letters guessed.
        if letter == user_input:
            your_word = your_word + letter
            letters_guessed.append(user_input)
        # Iterates through the letters guessed to add a correctly guessed letter
        # to its correct place on a string value.
        elif letter in letters_guessed:
            your_word = your_word + letter
        # Letters that aren't guessed are a blank space.
        else:
            your_word = your_word + "_"

    # Number of attempts allowed.
    num_attempts = 7

    # Boolean status of whether or not the game is over.
    game_over = False

    # While loop runs until hangman is complete.
    while not game_over:
        # Additional user input.
        # Displays number of attempts left.
        print()
        print(f"You have {num_attempts} attempt(s) left.")
        user_input = input("Guess a letter: ").lower()
        print()

        # Initializes the word guessing string again.
        your_word = ""

        # Subtracts the number of attempts left by 1.
        if user_input not in word_to_guess:
            num_attempts -= 1

        # For loop iterates through the word being guessed.
        for letter in word_to_guess:
            # If a letter in the word being guessed is the user input,
            # then it will add the letter to the initialized string
            # as well as to the list of letters guessed.
            if letter == user_input:
                your_word = your_word + letter
                letters_guessed.append(user_input)
            # Else if iterates through the list of letters guessed and adds the
            # letter to the your word string.
            elif letter in letters_guessed:
                your_word = your_word + letter
            # If the user input isn't in the word to guess, the string will print a
            # blank space.
            else:
                your_word = your_word + "_"
        print(f"WORD TO GUESS: {your_word}")
        
        # If there are zero attempts left, the game is over.
        if num_attempts == 0:
            game_over = True
            print()
            print("***** GAME OVER *****")
            print()

        # If the blank spaces of the your word string are gone, the game ends.
        if "_" not in your_word:
            game_over = False
            print()
            print("***** YOU GUESSED THE WORD! *****")
            print()
            break

# Runs the main block of code.
if __name__ == "__main__":
    main()