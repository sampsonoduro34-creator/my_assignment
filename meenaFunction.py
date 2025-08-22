import random

# Function for multiplication table (up to 12)
def multiplication_table(number):
    print(f"\nMultiplication Table for {number} (up to 12):\n")
    for i in range(1, 13):
        print(f"{number} x {i} = {number * i}")

# Function for number guessing game
def guessing_game():
    print("\nWelcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
            break

# Main menu
choice = input("Enter 'table' for multiplication table or 'game' for guessing game: ").strip().lower()

if choice == "table":
    num = int(input("Enter a number: "))
    multiplication_table(num)
elif choice == "game":
    guessing_game()
else:
    print("Invalid choice.")