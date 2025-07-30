"""
main.py: druhý projekt do Engeto Online Python Akademie

author: David Krbušek
email: davidkrbusek@gmail.com
"""

import random

def main() -> None:
    """
    This function is to run the Bulls and Cows game.
    It covers the game initialization, user input, as well as game loop logic.
    Returns:
        None
    """
    print(f"Hi there, welcome to the game!\n"
        f"{'-' * 47}\n"
        f"I've generated a random 4 digit number for you.\n"
        f"Let's play a bulls and cows game.\n"
        f"{'-' * 47}\n"
        f"Enter a number:\n"
        f"{'-' * 47}")

    # Function to generate a random 4-digit number with unique digits
    def generate_4_digit_number():
        """
        Generate a random 4-digit number with all unique digits.
        Returns:
        str: a 4-digit number where no digits are repeated.
        """
        while True:
            number = str(random.randint(1000, 9999))
            if len(set(number)) == 4:
                return number

    # Function to calculate bulls and cows
    def calculate_bulls_and_cows(secret, guess):
        """
        Calculate the number of bulls and cows in the game.
        Bulls are correct digits in the correct position,
        cows are correct digits in the wrong position.
        Args:
            secret (str): The secret number.
            guess (str): The player's guess.
        Returns:
            Tuple[int, int]: A tuple containing the number of bulls and cows.
        """
        bulls = sum(s == g for s, g in zip(secret, guess))
        cows = sum(min(secret.count(digit), guess.count(digit)) for digit in set(guess)) - bulls
        return bulls, cows


    # Generate the secret number
    secret_number = generate_4_digit_number()

    # Attempt counter
    guess_count = 0

    # Number input by the player
    player_guess = input(">>>")

    # Check if the input is a valid 4-digit number with unique digits and does not start with 0
    while True:
        if len(player_guess) == 4 and player_guess.isdigit() and len(set(player_guess)) == 4 and player_guess[0] != '0':
            break
        else:   
            print("Invalid input. Please enter a 4-digit number with unique digits that does not start with 0.")
            player_guess = input()

    # Game loop
    while player_guess != secret_number:
        guess_count += 1
        bulls, cows = calculate_bulls_and_cows(secret_number, player_guess)
        if bulls == 1:
            bull_word = "bull"
        else:
            bull_word = "bulls"
        if cows == 1:
            cow_word = "cow"
        else:
            cow_word = "cows"
        print(f"{bulls} {bull_word}, {cows} {cow_word}")
        print("-" * 47)
        player_guess = input(">>>")    
    guess_count += 1

    # game loop ends when the player guesses the number correctly
    if player_guess == secret_number:
        print(f"Correct! You've guessed the number in\n"
              f"{guess_count} guesses.\n"
              f"{'-' * 47}\n"
              f"Thats amazing!")
if __name__ == "__main__":
    main()