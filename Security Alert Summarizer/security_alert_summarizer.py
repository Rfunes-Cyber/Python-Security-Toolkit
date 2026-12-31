import json # Imported libraries

def load_alerts(): # Read security alerts from a JSON file
    try:
        with open("alerts.json", "r", encoding="utf-8") as f:
            contents = json.load(f)
        return contents

    except FileNotFoundError:
        print("Error: file was not found.")
        return None
    except PermissionError:
        print("Error: Can't read file contents.")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in the file.")
        return None


def extract_information(contents): # Extract important information
    alert_types = {}

    for alert in contents:
        alert_type = alert.get("type", "Unknown")
        alert_types[alert_type] = alert_types.get(alert_type, 0) + 1
    
    return alert_types
    
def count_alerts(contents): # Categorize and count alerts
    high = 0
    medium = 0
    low = 0
    other = 0

    for alert in contents:
        severity = alert.get("severity")

        if severity == "High":
            high += 1      
        elif severity == "Medium":
            medium += 1
        elif severity == "Low":
            low += 1
        else:
            other +=1

    print(f"High\t{high}\nMedium\t{medium}\nLow\t{low}\nOther\t{other}")

def highlight_findings(contents): # Highlight important findings
       
    for alert in contents:
        severity = alert.get("severity")

        if severity == "High":
            severity_type = alert.get("type", "Unknown")
            severity_host = alert.get("host", "Unknown")
            severity_timestamp = alert.get("timestamp", "Unknown")
            severity_description = alert.get("description", "Unknown")

            print(f"High Severity Alert: {severity_type}")
            print(f"Host: {severity_host}")
            print(f"Timestamp: {severity_timestamp}")       
            print(f"Description: {severity_description}")
            print()

def main(): # Generate a readable report
    while True:
        data = load_alerts()


        if data is None:
            break
        else: 
            print("We will now be reviewing 'alerts.json'...\n")
            print(f"Total security alerts:  {len(data)}")
            print()
            print("Severity Breakdown")
            count_alerts(data)
            alert_counts = extract_information(data)
            print()
            print("Alert Type Breakdown")
            for key, value in alert_counts.items():
                print(f"{key}: {value}")
            print()
            print("High-Severity Findings")
            highlight_findings(data)

        replay = input("Would you like to review the file again? (yes/no): ")
        if replay.lower().strip() != "yes":
            print("Thank you for reviewing!")
            break

if __name__ == "__main__":
    main()