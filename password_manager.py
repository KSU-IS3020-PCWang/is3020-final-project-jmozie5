"""
Secure Password Manager
IS 3020 Final Project
Author: Joseph Mozie

This application allows users to store, search, update,
and delete login information using a CSV file.
"""

import csv


FILE_NAME = "accounts.csv"


# Load accounts from CSV file
def load_data():
    accounts = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                accounts.append(row)

    except FileNotFoundError:
        print("No account file found. Starting a new file.")

    return accounts


# Save accounts to CSV file
def save_data(accounts):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["Website", "Username", "Password"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(accounts)

# Check if a password is strong
def check_password_strength(password):

    if len(password) < 8:
        print("Weak password: Must be at least 8 characters long.")
        return False

    has_letter = False
    has_number = False

    for character in password:
        if character.isalpha():
            has_letter = True
        if character.isdigit():
            has_number = True

    if has_letter and has_number:
        print("Strong password!")
        return True
    else:
        print("Weak password: Include both letters and numbers.")
        return False

# Add a new account
def add_account(accounts):
    print("\n--- Add New Account ---")

    website = input("Enter website name: ")
    username = input("Enter username/email: ")
    while True:
        password = input("Enter password: ")

        if check_password_strength(password):
            break

    new_account = {
        "Website": website,
        "Username": username,
        "Password": password
    }

    accounts.append(new_account)

    save_data(accounts)

    print("Account added successfully!")

# Display all saved accounts
def display_accounts(accounts):
    print("\n--- Saved Accounts ---")

    if len(accounts) == 0:
        print("No accounts saved.")
        return

    for index, account in enumerate(accounts, start=1):
        print(f"\nAccount #{index}")
        print("Website:", account["Website"])
        print("Username:", account["Username"])
        print("Password:", account["Password"])

# Search for an account
def search_account(accounts):
    print("\n--- Search Account ---")

    search = input("Enter website name to search: ")

    found = False

    for account in accounts:
        if account["Website"].lower() == search.lower():
            print("\nAccount Found:")
            print("Website:", account["Website"])
            print("Username:", account["Username"])
            print("Password:", account["Password"])

            found = True
            break

    if found == False:
        print("Account not found.")

# Update an existing password
def update_password(accounts):
    print("\n--- Update Password ---")

    website = input("Enter website name: ")

    for account in accounts:
        if account["Website"].lower() == website.lower():
            while True:
                new_password = input("Enter new password: ")

                if check_password_strength(new_password):
                    account["Password"] = new_password
                    break

            save_data(accounts)

            print("Password updated successfully!")
            return

    print("Account not found.")

# Delete an account
def delete_account(accounts):
    print("\n--- Delete Account ---")

    website = input("Enter website name to delete: ")

    for account in accounts:
        if account["Website"].lower() == website.lower():

            confirm = input("Are you sure? (yes/no): ")

            if confirm.lower() == "yes":
                accounts.remove(account)
                save_data(accounts)
                print("Account deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Account not found.")

# Display menu
def display_menu():
    print("\n--- Secure Password Manager ---")
    print("1. Add Account")
    print("2. View Accounts")
    print("3. Search Account")
    print("4. Update Password")
    print("5. Delete Account")
    print("6. Exit")


# Main program
def main():

    accounts = load_data()

    while True:

        display_menu()

        choice = input("Choose an option: ")

        if choice == "1":
            add_account(accounts)

        elif choice == "2":
            display_accounts(accounts)

        elif choice == "3":
            search_account(accounts)

        elif choice == "4":
            update_password(accounts)

        elif choice == "5":
            delete_account(accounts)

        elif choice == "6":
            save_data(accounts)
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
