# Henry Johnston
# CIS256 Spring 2026
# Exercise Assignment 4

import unittest

from guess_the_word import main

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
print(word_to_guess)

# Test input.
test_input = input("Test input: ")

class testHangman(unittest.TestCase):
    def test_list(self):
        assert word_to_guess in word_list

    def test_guess(self):
        assert test_input in word_to_guess

# Runs the main block of code.
if __name__ == "__main__":
    unittest.main()

    

    