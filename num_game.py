import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Hi, I'm thinking of a number between 1 to 100.")
print("Can you guess what it is?")

while True:
    try:
        guess = int(input("Enter your guess: "))

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You've guessed the number.")
            break  # Exit 
    except ValueError:
        print("Please enter a valid number.")

        
