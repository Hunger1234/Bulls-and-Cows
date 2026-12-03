# Bulls and Cows

A number guessing game in the command line. The program picks a secret four-digit number and the player tries to guess it in as few attempts as possible. Created as the second project of the Engeto Online Python Academy.

## How to play

- The secret number has four different digits and does not start with 0.
- After each guess, the program tells you how many **bulls** (correct digit in the correct position) and **cows** (correct digit in the wrong position) you have.
- Invalid guesses, such as repeated digits or a leading zero, are rejected with a short explanation.
- The game ends when you guess the number and shows how many guesses it took.

## Requirements

Python 3.8 or newer. No external libraries are needed.

## Usage

```bash
python main.py
```

## Example

```
Hi there, welcome to the game!
-----------------------------------------------
I've generated a random 4 digit number for you.
Let's play a bulls and cows game.
-----------------------------------------------
Enter a number:
-----------------------------------------------
1234
1 bull, 2 cows
-----------------------------------------------
```
