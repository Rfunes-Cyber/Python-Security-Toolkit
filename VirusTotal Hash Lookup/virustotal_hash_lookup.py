import string # Imported libraries
import requests
import os

from dotenv import load_dotenv
load_dotenv()


def get_hash(): # Gets the user inputted Hash characters
    choice = input("Please enter your SHA-256 Hash here: ").strip()
    return choice


def validate_hash(choice): # Validate the hash/Checks length and hexadecimal characters   
    if len(choice) == 64 and all(c in string.hexdigits for c in choice):
        return True
    else:
        print("Invalid SHA-256 hash. Must contain exactly 64 hexadecimal characters.")
        return False


def virustotal_request(file_hash): # Request a VirusTotal Report/Authenticates using an API key
    url = (f"https://www.virustotal.com/api/v3/files/{file_hash}")
    api_key = os.getenv("API_KEY")
    headers = {"x-apikey": api_key }

    if api_key:
        try: 
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            data = response.json()
            return data

        except requests.exceptions.HTTPError as http_error:
            status = response.status_code

            if status == 400:
                print("Bad Request: Check your hash format or parameters.")
            elif status == 401:
                print("Unauthorized: Your API key is missing or invalid.")
            elif status == 403:
                print("Forbidden: Your API key has denied access to the requested operation.")
            elif status == 404:
                print("Not Found: That hash or resource does not exist in the database.")
            elif status == 429:
                print("Rate Limit Exceeded: You hit the API quota. Slow down requests.")
            elif status >= 500:
                print(f"Server Error ({status}): The API service is having issues.")
            else:
                print(f"Unexpected HTTP error ({status}): {http_error}")

        except requests.exceptions.Timeout:
            print("Request timed out. Check your connection or try again.")

        except requests.exceptions.RequestException as error:
            print(f"Network error: {error}")

    else:
        print("Missing API key. Please check your .env configuration")

def display_results(report):
    attributes = report.get("data", {}).get("attributes", {})
    stats = attributes.get("last_analysis_stats", {})

    if stats:
        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)
        harmless = stats.get("harmless", 0)
        undetected = stats.get("undetected", 0)

        print(f"Malicious: {malicious}\nSuspicious: {suspicious}\nHarmless: {harmless}\nUndetected: {undetected}")

    else:
        print("No analysis statistics available for this hash.")
        return
    
def main(): # Display the results/Offer another lookup
    while True:
        file_hash = get_hash()
        print(f"The hash you entered is: {file_hash}")

        if validate_hash(file_hash):
            report = virustotal_request(file_hash)

        else:
            continue

        if report is not None:
                display_results(report)
    
        replay = input("Would you like to do another lookup? (yes/no): ")
        if replay.lower().strip() != "yes":
                print("Thank you for checking!")
                break

if __name__ == "__main__":
    main()