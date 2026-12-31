# VirusTotal Hash Lookup

## Description
- A Python program that allows users to check SHA-256 file hashes against the VirusTotal database.
- The program validates user input, authenticates with the VirusTotal API, retrieves existing file analysis reports, and displays security detection statistics in a readable format.

## Features
- Accepts user-provided SHA-256 hashes.
- Validates hashes for exactly 64 hexadecimal characters.
- Authenticates requests using a VirusTotal API key.
- Stores the API key outside the source code using a `.env` file.
- Retrieves existing VirusTotal file reports.
- Displays malicious, suspicious, harmless, and undetected counts.
- Handles common HTTP errors, timeouts, and network issues.
- Detects missing API keys and unavailable analysis statistics.
- Supports multiple lookups through a replay loop.

## Installation and Setup
Make sure Python is installed on your computer.

### 1. Clone the repository:

```bash
git clone <repository-url>
```
### 2. Navigate to the project folder:

```bash
cd <repository-folder>
```
### 3. Install Dependencies
Open a terminal in the project directory and run:
```bash
pip install requests python-dotenv
```

### 4. Configure the API Key

Create a `.env` file in the project directory and add:

```env
API_KEY=your_virustotal_api_key
```

Replace the placeholder with your actual VirusTotal API key.

The program uses `load_dotenv()` and `os.getenv()` to retrieve the key securely from the local environment.

### 5. Protect Sensitive Information

Make sure `.env` is included in `.gitignore`

## 6. Run the Program
Run the program using:

```bash
python virustotal_hash_lookup.py
```
1. Enter a valid SHA-256 hash.
2. The program validates the hash.
3. If valid, it requests an existing VirusTotal report.
4. The program displays the available security statistics.
5. Enter `yes` to perform another lookup or `no` to exit.

## Example Output

The following results were returned when testing with the EICAR antivirus test file hash:

```text
Please enter your Hash here: 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

The hash you entered is: 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

Malicious: 64
Suspicious: 0
Harmless: 0
Undetected: 2

Would you like to do another lookup? (yes/no):
```

The EICAR test file is a harmless antivirus test sample designed to trigger security detections. The example demonstrates the API lookup and reporting functionality.

Detection counts may change as VirusTotal updates its analysis results.

## Error Handling

The program handles several common issues:

- Invalid SHA-256 hash format.
- Missing or invalid API key.
- HTTP 400 – Bad request.
- HTTP 401 – Unauthorized.
- HTTP 403 – Forbidden.
- HTTP 404 – File report not found.
- HTTP 429 – API rate limit exceeded.
- HTTP 500+ – Server errors.
- Request timeouts and network connection failures.
- Missing file analysis statistics.

## Challenges and What I Learned
- Learning how to authenticate API requests using HTTP headers.
- Understanding how to store sensitive API credentials using environment variables.
- Navigating nested JSON dictionaries to extract specific security statistics.
- Handling different HTTP errors and failed API requests.
- Organizing input validation, API requests, and result displays into separate functions.

## Limitations
- Only supports SHA-256 hash lookups.
- Requires an internet connection and a valid VirusTotal API key.
- Does not upload or scan files directly.
- Only retrieves reports already available in the VirusTotal database.
- Subject to VirusTotal API usage limits.

## Author
Raymond Funes