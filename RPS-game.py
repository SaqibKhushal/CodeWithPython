import random

choices = ['rock', 'paper', 'scissors']
print("✊ ✋ ✌ Welcome to Rock, Paper, Scissors!")

while True:
    user = input("Choose rock, paper, or scissors (or 'q' to quit): ").lower()
    if user == 'q':
        print("👋 Thanks for playing!")
        break

    if user not in choices:
        print("❌ Invalid choice. Try again.")
        continue

    computer = random.choice(choices)
    print(f"Computer chose {computer}.")

    if user == computer:
        print("🤝 It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        print("✅ You win!")
    else:
        print("💻 Computer wins!")