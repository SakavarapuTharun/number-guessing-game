import random

print("🎮 Welcome to the Number Guessing Game!")
print("I have chosen a number between 1 and 100.")

secret_number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("📉 Too Low!")

    elif guess > secret_number:
        print("📈 Too High!")

    else:
        print("\n🎉 Correct! You guessed the number.")
        print("Total Attempts:", attempts)
        break