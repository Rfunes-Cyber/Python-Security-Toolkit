# Security Alert Summarizer

## Description
- A Python program that reads security alerts from a local JSON file and generates an easy-to-read summary.
- The program counts alerts by severity, identifies common alert types, and highlights high-severity events that may need further investigation.

## Features
- Reads security alerts from a local JSON file.
- Counts alerts by severity (High, Medium, Low, and Other).
- Identifies and counts different alert types.
- Highlights high-severity alerts with their host, timestamp, and description.
- Handles missing files and invalid JSON.
- Displays a readable summary in the terminal.
- Allows users to review the file again.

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
python security_alert_summarizer.py
```
The program will read alerts.json and display the total number of alerts, severity breakdown, alert types, and high-severity findings.

## Challenges and What I Learned
- Practiced reading and processing JSON files using Python.
- Used dictionaries to count different alert types without creating individual counters.
- Practiced organizing security information into a readable report.

## Limitations
- Only reads security alerts from a local JSON file.
- Does not connect directly to a SIEM or monitor alerts in real time.
- Requires the JSON file to contain a list of properly structured alert objects.
- Only highlights alerts marked as High severity.
- Does not modify or save reports to another file.

## Author
- Raymond Funes