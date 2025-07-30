"""
main.py: druhý projekt do Engeto Online Python Akademie

author: David Krbušek
email: davidkrbusek@gmail.com
"""

import random

print(f"Hi there, welcome to the game! \n"
      f" '-' * 47 \n"
      f"I've generated a random 4 digit number for you.\n"
      f"Let's play a bulls and cows game. \n"
      f"'-' * 47 \n"
      f"Enter a number: \n"
      f"'-' * 47")

# Function to generate a random 4-digit number with unique digits
def generate_4_digit_number():
    while True:
        number = str(random.randint(1000, 9999))
        if len(set(number)) == 4:
            return number

# Generate the secret number
secret_number = generate_4_digit_number()

# Attempt counter
guess_count = 0

# Number input by the player
player_guess = input(">>> ")

# Check if the input is a valid 4-digit number with unique digits and does not start with 0
while True:
    if len(player_guess) == 4 and player_guess.isdigit() and len(set(player_guess)) == 4 and player_guess[0] != '0':
        break
    else:   
        print("Invalid input. Please enter a 4-digit number with unique digits that does not start with 0.")
        player_guess = input()

# Function to calculate bulls and cows
def calculate_bulls_and_cows(secret, guess):
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(min(secret.count(digit), guess.count(digit)) for digit in set(guess)) - bulls
    return bulls, cows


# Game loop
while player_guess != secret_number:
    guess_count += 1
    bulls, cows = calculate_bulls_and_cows(secret_number, player_guess)
    if bulls == 0 and cows == 0:
        print(f"{bulls} bulls, {cows} cows")
    elif bulls == 0 and cows == 1:
        print(f"{bulls} bulls, {cows} cow")
    elif bulls == 0 and cows > 1:
        print(f"{bulls} bulls, {cows} cows")
    elif bulls == 1 and cows == 0:
        print(f"{bulls} bull, {cows} cows")
    elif bulls > 1 and cows == 0:
        print(f"{bulls} bulls, {cows} cows")
    elif bulls == 1 and cows == 1:
        print(f"{bulls} bull, {cows} cow")
    elif bulls > 1 and cows == 1:
        print(f"{bulls} bulls, {cows} cow")
    elif bulls == 1 and cows > 1:
        print(f"{bulls} bull, {cows} cows")
    else:
        print(f"{bulls} bulls, {cows} cow")
    print("-" * 47)
    player_guess = input(">>> ")
guess_count += 1

# game loop ends when the player guesses the number correctly
if player_guess == secret_number:
    print(f"Correct! You've guessed the number in \n"
         f"{guess_count} guesses. \n"
         f"{'-' * 47}\n"
         f"Thats amazing!")
