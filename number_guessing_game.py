import random

print("===========================")
print("   Number Guessing Game    ")
print("===========================")

secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 7

print("I have chosen a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess it.\n")

while attempts < max_attempts:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    # Check range
    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.\n")
        continue

    attempts += 1

    if guess == secret_number:
        print(f"\nCongratulations! You guessed it in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("Too low! Try again.\n")
    else:
        print("Too high! Try again.\n")

else:
    print(f"\nGame Over! The number was {secret_number}.")