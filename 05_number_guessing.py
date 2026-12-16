import random


def play_game():
    print("\n====== NUMBER GUESSING CHALLENGE ======")

    print("1. Easy (1-20)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    choice = input("Select a difficulty:")

    settings = {
        "1": (20, 7),
        "2": (50, 6),
        "3": (100, 5)
    }

    if choice not in settings:
        print("Invalid difficulty!")
        return

    maximum, attempts = settings[choice]
    secret = random.randint(1, maximum)

    print(f"\nGuess a number between 1 and {maximum}.")
    for attempt in range(1, attempts + 1):
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Enter a valid number!")
            continue

        if guess == secret:
            score = (attempts - attempt + 1) * 10

            print("Correct! You won!")
            print("Your score:", score)
            return

        if guess < secret:
            print("Too low! Try higher.")
        else:
            print("Too high! Try lower.")

        print("Attempts remaining:", attempts - attempt)

    print("\nGame Over!")
    print("The correct number was:", secret)


while True:
    play_game()
    again = input("\nPlay again? (yes/no): ").lower()

    if again != "yes":
        print("Thanks for playing!")
        break