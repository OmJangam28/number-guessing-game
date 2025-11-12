

import random

while True:  # Allows replaying the whole game
    print("Welcome to the Number Guessing Game 🎯")
    print("Choose your difficulty level:")
    print(" Easy   : Numbers between 1 and 50")
    print(" Medium : Numbers between 1 and 100")
    print(" Hard   : Numbers between 1 and 500")

    difficulty = input("Enter the difficulty you want to choose: ").lower()

    if difficulty == "easy":
        low, high = 1, 50
        max_attempts = 10
    elif difficulty == "medium":
        low, high = 1, 100
        max_attempts = 7
    elif difficulty == "hard":
        low, high = 1, 500
        max_attempts = 5
    else:
        print("Invalid choice! Defaulting to HARD mode (1-500).")
        low, high = 1, 500
        max_attempts = 5
        difficulty = "hard"

    target_number = random.randint(low, high)
    print(f"\nI'm thinking of a number between {low} and {high}. Try to guess it!")

    attempts = 0

    while attempts < max_attempts:
        print("\n(Remember: use whole numbers only — no commas)")
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print(" Invalid input! Please enter a valid number.")
            continue

        attempts += 1

        if guess < target_number:
            print("Too low!")
        elif guess > target_number:
            print("Too high!")
        else:
            print(f" You got it! The correct number was {target_number}.")
            print(f"You guessed it in {attempts} tries.")
            break

        # Show remaining attempts
        if attempts < max_attempts:
            print(f"Attempts left: {max_attempts - attempts}")
        else:
            print(" Game over! You've used all your attempts.")
            print(f"The correct number was {target_number}.")

    # Ask to play again
    play_again = input("\nPlay again? (y/n): ").lower()
    if play_again != "y":
        print("Thanks for playing! ")
        break
