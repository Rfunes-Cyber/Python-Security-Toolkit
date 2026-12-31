# IP Address Lookup Tool

## Description
- This python program validates IP addresses and retrieves information using an external API.

## Features
- Validates IPv4 and IPv6 addresses.
- Identifies globally routable and non-global IP addresses.
- Retrieves IP information from an API.
- Handles API errors and timeouts.

## Installation
Make sure Python is installed.

```bash
python -m pip install requests pytest
```

## How to Run
Run the program using:

```bash
python ip_address_lookup.py
```

## Running Unit Tests
Run the tests using:

```bash
python -m pytest -v
```

## Challenges and What I Learned
- I learned how to work with APIs, retrieve JSON data, handle errors using try/except, and test functions using pytest and mocking.

## Limitations
- Requires an internet connection for API lookups.
- IP location information depends on the accuracy of the API.
- Private and non-global IP addresses are not sent to the API.

## Author
- Raymond Funes