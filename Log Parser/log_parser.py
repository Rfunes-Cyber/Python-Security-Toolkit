def get_log_file(): # Read a user inputted sample security log file
    choice = input("Please enter the log file: ")
    return choice

def open_files(choice): # Open and read the security log file
    with open(choice, "r", encoding="utf-8") as f:
        contents = f.read()
    return contents

def log_events(contents): # Count errors, warnings, and failed login attempts.
    info_count = 0
    warning_count = 0
    error_count = 0
    failed_login_count = 0
    failed_users = {}

    for line in contents.splitlines():
        if "INFO" in line:
            info_count += 1
            print(line)
        elif "WARNING" in line:
            warning_count += 1
            print(line)
        elif "ERROR" in line:
            error_count += 1
            print(line)
        if "Failed login" in line:
            failed_login_count += 1

            parts = line.split()
            username = parts[-1]
            failed_users[username] = failed_users.get(username, 0) + 1      

    print(f"INFO events: {info_count}\nWARNING events: {warning_count}\nERROR events: {error_count}")
    total = info_count + warning_count + error_count
    print(f"Total events: {total}\nFailed login attempts: {failed_login_count}\nFailed login attempts by user: {failed_users}")
    return failed_users 

def detect_suspicious_activity(failed_users): # This function will identify users with repeated failed login attempts
    for username, count in failed_users.items():
        if count >= 2:
            print(f"Potential suspicious activity detected!\nUser {username} has {count} failed login attempts.")
    
def main(): # Display a readable summary of its findings
    while True:
        log_file = get_log_file()
        print(f"The security log file we'll be analyzing is: {log_file}")

        try: 
            contents = open_files(log_file)
            failed_users = log_events(contents)
            detect_suspicious_activity(failed_users)

        except FileNotFoundError:
            print("Log file not found.")

        except PermissionError:
            print("Permission denied. Unable to read log file.")

        replay = input("Would you like to check another file? (yes/no): ")

        if replay.strip().lower() != "yes":
            print("Thank you for checking!")
            break
    
if __name__ == "__main__":
    main()