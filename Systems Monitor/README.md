# Systems Monitor

## Description
- A Python program that retrieves and displays basic system information, including CPU, RAM, and disk usage.
- The program also identifies the top five running processes using the most memory and displays everything in a readable terminal report.

## Features
- Displays CPU, RAM, and disk usage.
- Converts memory and disk sizes into readable units (MB, GB, TB).
- Identifies the top five processes using the most RAM.
- Displays process names, PIDs, and memory usage percentages.
- Sorts processes from highest to lowest memory usage.
- Allows users to refresh the report.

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

Install the required library:

```bash
python -m pip install psutil
```

## How to Run
Run the program using:

```bash
python systems_monitor.py
```
The program will display your system statistics and the top five processes using the most memory. Enter `yes` to refresh the information or `no` to exit.

## Challenges and What I Learned
- Learned how to use the `psutil` library to retrieve system and process information.
- Gained a better understanding of basic system monitoring.

## Limitations
- Only displays system information when the program is run or refreshed.
- Does not continuously monitor processes in real time.
- Only displays the five processes using the most RAM.
- Disk usage is based on the system's root drive rather than all installed drives.
- Does not save reports or historical system information.

## Author
- Raymond Funes