import secrets # Imported Libraries
import string

upper = string.ascii_uppercase
lower = string.ascii_lowercase
digits = string.digits
symbols = string.punctuation
all_chars = upper + lower + digits + symbols

print("Welcome to the Password Generator!")

while True:
    try:
        length = int(input("How many characters would you like? (12-16): "))
        if length < 12 or length > 16:
            print("Please enter a number between 12 and 16.")
            continue
    except ValueError:
        print("Invalid choice. Please enter a whole number.")
        continue
    required_chars = [
        secrets.choice(upper),
        secrets.choice(lower),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    remaining_chars = [secrets.choice(all_chars) for _ in range(length - 4)]
    password_list = required_chars + remaining_chars

    for i in range(len(password_list) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_list[i], password_list[j] = password_list[j], password_list[i]

    password = "".join(password_list)
    print(f"\nYour generated password: {password}")

    replay = input("Would you like another password? (yes/no): ")
    if replay.lower().strip() != "yes":
        print("Come back anytime!")
        break