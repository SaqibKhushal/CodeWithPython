import random

def get_display_word(word, guessed_letters):
    return ' '.join([letter if letter in guessed_letters else '_' for letter in word])

def hangman():
    words = ["python", "developer", "program", "hangman", "jarvis"]
    word = random.choice(words)
    guessed_letters = set()
    attempts = 6

    print("🎯 Welcome to Hangman!")
    print("Guess the word, one letter at a time.")

    while attempts > 0:
        display = get_display_word(word, guessed_letters)
        print(f"\nWord: {display}")
        print(f"Remaining attempts: {attempts}")
        
        guess = input("Enter a letter: ").lower()
        if not guess.isalpha() or len(guess) != 1:
            print("❌ Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue

        guessed_letters.add(guess)
        if guess not in word:
            attempts -= 1
            print("❌ Wrong guess!")
        else:
            print("✅ Good guess!")

        if all(letter in guessed_letters for letter in word):
            print(f"\n🎉 Congrats! You guessed the word: {word}")
            break
    else:
        print(f"\n💀 Game Over! The word was: {word}")

hangman()