import random
import time

def memory_game():
    print("🧠 Welcome to the Number Memory Game!")
    level = 1

    while True:
        number = ''.join([str(random.randint(0, 9)) for _ in range(level)])
        print(f"\nLevel {level}: Memorize this number:")
        print(number)
        time.sleep(2)  # Show number for 2 seconds
        print("\033c", end="")  # Clear console (works in some terminals)

        user_input = input("Enter the number: ")

        if user_input == number:
            print("✅ Correct! Moving to next level.")
            level += 1
        else:
            print(f"❌ Wrong. The number was {number}")
            print(f"🏁 You reached level {level}.")
            break

memory_game()