# File Hash Checker using SHA-256

## Description
- The program allows users to enter a file path, read the file in binary mode, and generate its SHA-256 hash. This program helps verfiy file integrity and detect changes to file contents.

## Features
- Calculates SHA-256 hashes for files.
- Accepts file paths entered by the user.
- Reads files in binary mode (rb).
- Handles FileNotFoundError when a file cannot be found.
- Handles PermissionError when access to a file is denied.
- Allows users to check multiple files without restarting the program.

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
python file_hash_checker.py
```
1. Enter the path of the file you want to check.
2. The program reads the file and calculates its SHA-256 hash.
3. The generated hash is displayed in the terminal.
4. Choose whether to check another file or exit the program.

## Challenges and What I Learned
- Understood why files are read in binary mode when calculating hashes. 
- Learned that even a small change to a file's contents produces a different SHA-256 hash.
- Tested the program with normal files, empty files, nonexistent files, and restricted files.

## Limitations
- Only supports SHA-256 hashing. 
- Requires users to manually enter a file path.
- Reads the entire file to memory, which may be inefficient for very large files.
- Does not automatically compare the generated hash against known trusted hash.
- A file's hash alone cannot determine whether the file is safe or malicious.

## Author
- Raymond Funes