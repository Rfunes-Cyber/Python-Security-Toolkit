import hashlib # Imported libraries
import json




def get_file_path(): # Allows users to insert their desired file of choice
    choice = input("Please enter your file path: ").strip()
    return choice




def open_files(choice): # Allows the file inserted to be opened and read.
    with open(choice, "rb") as f:
        contents = f.read()  
    return contents




def calc_hash(contents): # Calculates user file hash
    sha256_hash = hashlib.sha256()
    sha256_hash.update(contents)
    hash_value = sha256_hash.hexdigest()
    return hash_value




def save_hash(file_path, hash_value): # Save a new file's original hash
    try:
        baseline = load_json()

    except FileNotFoundError:
        baseline = {}

    if file_path in baseline:
        print("A baseline already exists for this file.")
        return

    baseline[file_path] = hash_value

    with open("data.json", "w", encoding="utf-8") as f:
            json.dump(baseline, f, indent=4)

    print("File baseline saved successfully!")
    
        




def load_json():  # open JSON file and parse contents
    with open("data.json", "r", encoding="utf-8") as f:
        baseline = json.load(f)

    return baseline




def display_hash(hash_value): # Displays the file the user inserted
    print(f"Current SHA-256: {hash_value}")




def check_integrity(file_path, hash_value, baseline): # Check integrity
    saved_hash = baseline.get(file_path)

    if saved_hash is None:
        print("No baseline found for this file.")

    elif saved_hash == hash_value:
        print("File integrity verified! No changes detected.")

    else:
        print("WARNING! File Modification Detected!")
   


def main():
    while True:
        file_path = get_file_path()
        print(f"The file name you entered is: {file_path}")

        try: # Open the file and calculate its current hash
            contents = open_files(file_path)
            hash_value = calc_hash(contents)
            display_hash(hash_value)

            try:
                baseline = load_json()
            except FileNotFoundError:
                baseline = {}

            if file_path in baseline:
                print(f"Original SHA-256: {baseline[file_path]}")
                check_integrity(file_path, hash_value, baseline)
            else: 
                print("No baseline found for this file.")
                save_choice = input("Would you like to save a new baseline? (yes/no): ")

                if save_choice.strip().lower() == "yes":
                    save_hash(file_path, hash_value)
                else:
                    print("Baseline was not saved.")
            
        except FileNotFoundError:
            print("File not found.")

        except PermissionError:
            print("Permission denied. Unable to read this file.")

        replay = input("Would you like to compare another file? (yes/no): ")
        if replay.lower().strip() != "yes":
            print("Thank you for checking!")
            break

if __name__ == "__main__":
    main()