import json
import os
from datetime import datetime
import hashlib

DATABASE = "accounts.json"
LOG_FILE = "login_activity.txt"
MAX_ATTEMPTS = 3

def load_accounts():
    if os.path.exists(DATABASE):
        with open(DATABASE, "r") as file:
            return json.load(file)
    return {}

def save_accounts(accounts):
    with open(DATABASE, "w") as file:
        json.dump(accounts, file, indent=4)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def log_activity(message):
    with open(LOG_FILE, "a") as file:
        file.write(f"{datetime.now()} - {message}\n")

def register(accounts):
    username = input("Create username: ")
    if username in accounts:
        print("Username already exists.")
        return
    
    password = input("Create password ")

    accounts[username] = {
        "password": hash_password(password),
        "failed_attempts": 0,
        "locked": False
    }

    save_accounts(accounts)
    log_activity(f"New account registered: {username}")
    print("Account created successfully.")


def login(accounts):
    username = input("Username: ")

    if username not in accounts:
        print("Account not found.")
        log_activity(f"Unknown username attempted login: {username}")
        return
    account = accounts[username]

    if account["locked"]:
        print("Account is locked ")
        return

    password = input("Password: ")

    if hash_password(password) == account["password"]:
        account["failed_attempts"] = 0
        print("Login successful!")
        save_accounts(accounts)
        log_activity(f"Successful login: {username}")

    else:
        account["failed_attempts"] += 1
        print("Incorrect password.")
        log_activity(f"Failed login: {username}")

        if account["failed_attempts"] >= MAX_ATTEMPTS:
            account["locked"] = True
            print("Account locked after 3 failed attempts.")

        save_accounts(accounts)


def main():
    accounts = load_accounts()

    while True:
        print("\n===== SECURITY SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Select option: ")

        if choice == "1":
            register(accounts)
        elif choice == "2":
            login(accounts)
        elif choice == "3":
            print("System shutting down.")
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()