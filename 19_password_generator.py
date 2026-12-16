import secrets
import string
import os

OUTPUT_FILE = "generated_passwords.txt"


def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase

    if use_lower:
        characters += string.ascii_lowercase

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += "!@#$%^&*()-_=+[]{}?"

    if not characters:
        print("Select at least one character type!")
        return None

    if length < 4:
        print("Password length must be at least 4.")
        return None

    password = []

    if use_upper:
        password.append(secrets.choice(string.ascii_uppercase))

    if use_lower:
        password.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        password.append(secrets.choice(string.digits))

    if use_symbols:
        password.append(secrets.choice("!@#$%^&*()-_=+[]{}?"))

    while len(password) < length:
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in "!@#$%^&*()-_=+[]{}?" for char in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Moderate"

    return "Strong"


def save_password(password):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as file:
        file.write(password + "\n")

    print("Password saved successfully!")


def create_password():
    try:
        length = int(input("Enter password length: "))

        if length < 4 or length > 128:
            print("Choose a length between 4 and 128.")
            return

        print("\nChoose character types:")
        upper = input("Include uppercase letters? (y/n): ").lower() == "y"
        lower = input("Include lowercase letters? (y/n): ").lower() == "y"
        digits = input("Include numbers? (y/n): ").lower() == "y"
        symbols = input("Include symbols? (y/n): ").lower() == "y"

        password = generate_password(
            length, upper, lower, digits, symbols
        )

        if password:
            print("\nGenerated password:", password)
            print("Strength:", check_strength(password))

            save = input("Save password to file? (y/n): ").lower()

            if save == "y":
                save_password(password)

    except ValueError:
        print("Please enter a valid number.")


def generate_multiple():
    try:
        amount = int(input("How many passwords? "))
        length = int(input("Password length: "))

        if amount < 1 or amount > 50:
            print("Choose between 1 and 50 passwords.")
            return

        if length < 4 or length > 128:
            print("Choose a length between 4 and 128.")
            return

        for number in range(amount):
            password = generate_password(
                length, True, True, True, True
            )

            print(f"{number + 1}. {password}")

    except ValueError:
        print("Enter valid numbers.")


def main():
    while True:
        print("\n================================")
        print("     SECURE PASSWORD GENERATOR")
        print("================================")
        print("1. Generate a custom password")
        print("2. Generate multiple passwords")
        print("3. View saved passwords file")
        print("4. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            create_password()

        elif choice == "2":
            generate_multiple()

        elif choice == "3":
            if os.path.exists(OUTPUT_FILE):
                with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
                    print("\n", file.read())
            else:
                print("No saved passwords found.")

        elif choice == "4":
            print("Password generator closed.")
            break

        else:
            print("Invalid selection!")


if __name__ == "__main__":
    main()