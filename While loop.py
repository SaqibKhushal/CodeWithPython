import random

def guess_the_number():
    number_to_guess = random.randint(1, 10)  # Random number between 1 and 10
    attempts = 0
    guess = None
    
    print("Guess the number between 1 and 10!")
    
    while guess != number_to_guess:  # Loop until correct guess
        guess = int(input("Enter your guess: "))
        attempts += 1
        
        if guess < number_to_guess:
            print("Too low! Try again.")
        elif guess > number_to_guess:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")

# Run the game
guess_the_number()