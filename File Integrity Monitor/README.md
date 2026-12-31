# File Integrity Monitor

## Description
- This Python program monitors file integrity by calculating and comparing SHA-256 hashes.
- The program allows users to select a file, save its original hash as a baseline, and check whether the file has been modified. The original hashes are stored in a JSON file so they can be used for future comparisons.

## Features
- Calculates SHA-256 hashes for user-selected files.
- Saves original file hashes in a JSON file.
- Uses dictionaries to store filenames and their hashes.
- Supports saving and monitoring multiple files.
- Loads previously saved hashes for future comparisons.
- Detects file modifications by comparing current and original hashes.
- Prevents existing baselines from being automatically overwritten.
- Allows users to save new baselines when a file has not been monitored before.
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
python file_integrity_monitor.py
```
1. Enter the name or path of the file you want to monitor.
2. The program reads the file and calculates its SHA-256 hash.
3. If no baseline exists, the program asks whether you want to save one.
4. If a baseline already exists, the program compares the saved hash with the current hash.
5. The program displays whether the file has changed or remains the same.
6. Choose whether to check another file or exit.

## Challenges and What I Learned
- Learned how to create and maintain a baseline for detecting file changes.
- Learned how to preserve existing data when adding new entries to a JSON file.
- Learned how file integrity monitoring can help identify changes to important files in a cybersecurity environment.

## Limitations
- Only supports SHA-256 hashing.
- Files must be checked manually; the program does not continuously monitor them.
- Detects changes to file contents but does not identify who made the changes.
- Does not monitor file permissions, ownership, or other metadata.
- Uses a local JSON file to store baselines, which is not protected against tampering.
- File paths must match the saved baseline entries for comparisons to work.
- Reads entire files into memory, which may be inefficient for very large files.
- Does not automatically recover from corrupted or invalid JSON data.

## Author
- Raymond Funes