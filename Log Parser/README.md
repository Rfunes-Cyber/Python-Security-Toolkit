# Log Parser

## Description
- This Python program reads and analyzes a security log file to identify different types of events and potential suspicious activity.
- The program counts INFO, WARNING, and ERROR events, tracks failed login attempts, and identifies users who have multiple failed logins.

## Features
- Reads and analyzes a user-provided security log file.
- Identifies and counts INFO, WARNING, and ERROR events.
- Counts the total number of log events.
- Detects failed login attempts.
- Tracks failed login attempts for individual users using a dictionary.
- Flags users with two or more failed login attempts as potentially suspicious.
- Handles FileNotFoundError and PermissionError.
- Allows users to analyze multiple files without restarting the program.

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
python log_parser.py
```
1. Enter the name or path of the log file you want to analyze.
2. The program reads the file and displays the log entries.
3. It counts the different event types and failed login attempts.
4. It displays the number of failed login attempts for each user.
5. If a user has two or more failed login attempts, the program displays a potential suspicious activity warning.
6. Choose whether to analyze another file or exit.

## Challenges and What I Learned
- Used split() and list indexing to extract usernames from log entries.
- Used try/except to handle missing files and permission errors without crashing the program.
- Learned how repeated failed login attempts can be used to identify potentially suspicious activity.

## Limitations
- Only supports the INFO, WARNING, and ERROR log levels.
- Designed to work with a specific sample log format.
- Assumes the username is the last word in a failed login entry.
- Uses a fixed threshold of two failed login attempts to flag potential suspicious activity.
- Does not analyze timestamps, source IP addresses, or other details that could help identify attacks.
- Reads the entire log file into memory, which may be inefficient for very large files.
- Does not support advanced log formats such as Windows Event Logs or JSON.

## Author
- Raymond Funes