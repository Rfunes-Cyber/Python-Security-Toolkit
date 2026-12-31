# Password Generator

## Description
- The program allows users to choose their desired password length and generates a password containing uppercase letters, lowercase letters, numbers, and special characters.

## Features
- Generates random passwords between 12 and 16 characters.
- Includes at least one uppercase letter, lowercase letter, number, and special character in every password.
- Randomizes the order of characters using the Fisher-Yates shuffle algorithm.
- Validates user input to prevent invalid password lengths.
- Allows users to generate multiple passwords without restarting the program.

## Installation
Make sure Python is installed on your computer.

Clone the repositroy:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd <repository-folder>
```

## How to Run
Run the program using:

```bash
python password_generator.py
```

1. Enter a password length between 12 and 16 characters.
2. The program generates a random password using letters, numbers, and special characters.
3. The generated password is displayed in the terminal.
4. Choose whether to generate another password or exit.

## Challenges and What I Learned
- Learned how the Fisher-Yates shuffle algorithm works to randomize character positions.
- Learned how to make sure a generated password includes at least one character from each required group.

## Limitations
- Password lengths are limited to 12–16 characters.
- Users cannot choose which character types to include or exclude.
- Passwords are displayed directly in the terminal.
- Does not save or manage generated passwords.

## Author
- Raymond Funes