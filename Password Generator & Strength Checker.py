import random
import string
import time
from colorama import Fore, Style, init
import pyfiglet

init(autoreset=True)

# Banner
def banner():
    print(Fore.MAGENTA + pyfiglet.figlet_format("PASS-CHECK"))
    print(Fore.CYAN + "Created by You | Version 1.0\n")

# Password Generator
def generate_password(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

# Custom Password Generator
def custom_password(word, length):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = word
    while len(password) < length:
        password += random.choice(chars)
    return password

# Strength Checker
def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score == 3:
        return "Medium"
    else:
        return "Strong"

# Crack Time Estimation
def crack_time(password):
    guesses = 95 ** len(password)
    seconds = guesses / (10**9)

    years = seconds // (60*60*24*365)
    seconds %= (60*60*24*365)
    months = seconds // (60*60*24*30)

    return f"{int(years)} years, {int(months)} months"

# Main Menu
def main():
    while True:
        banner()
        print(Fore.YELLOW + "Main Menu")
        print("1. Generate Password")
        print("2. Check Password")
        print("3. Exit")

        choice = input("Choose option (1/2/3): ")

        if choice == '1':
            print("\n1. Random Password")
            print("2. Custom Password")

            sub = input("Select option (1/2): ")

            if sub == '1':
                length = int(input("Enter password length: "))
                pwd = generate_password(length)

            elif sub == '2':
                word = input("Enter your word: ")
                length = int(input("Enter length: "))
                pwd = custom_password(word, length)

            else:
                continue

            print(Fore.GREEN + f"\nGenerated Password: {pwd}")
            print("Security Level:", check_strength(pwd))
            print("Estimated crack time:", crack_time(pwd))

            input("\nPress Enter to continue...")

        elif choice == '2':
            pwd = input("Enter password to check: ")
            print("Security Level:", check_strength(pwd))
            print("Estimated crack time:", crack_time(pwd))
            input("\nPress Enter to continue...")

        elif choice == '3':
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()