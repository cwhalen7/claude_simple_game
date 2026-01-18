#!/usr/bin/env python3
"""
Hello World Game - A simple number guessing game
"""

import random

def main():
    print("=" * 40)
    print("   Welcome to the Hello World Game!")
    print("=" * 40)
    print("\nHello, World! Let's play a guessing game.")
    print("I'm thinking of a number between 1 and 100.\n")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        attempts += 1
        remaining = max_attempts - attempts + 1

        try:
            guess = int(input(f"Attempt {attempts}/{max_attempts} - Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!\n")
            attempts -= 1
            continue

        if guess < secret_number:
            print("Too low! Try higher.\n")
        elif guess > secret_number:
            print("Too high! Try lower.\n")
        else:
            print(f"\nCongratulations! You guessed it in {attempts} attempts!")
            print("Hello, Winner! Thanks for playing!")
            return

    print(f"\nGame Over! The number was {secret_number}.")
    print("Hello, Better Luck Next Time!")

if __name__ == "__main__":
    main()
