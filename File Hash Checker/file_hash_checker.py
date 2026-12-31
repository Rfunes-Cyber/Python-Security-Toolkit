import hashlib

def get_file_path(): # Ask the user to enter a file path
    choice = input("Please enter your file path: ").strip()
    return choice

def open_files(choice): # Open and reads the file
    with open(choice, "rb") as f:
        contents = f.read()
    return contents
    

def calc_hash(contents): # Calculates the file's SHA-256 hash
    sha256_hash = hashlib.sha256()
    sha256_hash.update(contents)
    hash_value = sha256_hash.hexdigest()
    return hash_value


def display_hash(hash_value): # Displays the hash in a readable format
    print(f"The file hash is: {hash_value}")

def main(): 
    while True:
        file_path = get_file_path()
        print(f"The file name you entered is: {file_path}")

        try:
            contents = open_files(file_path)
            hash_value = calc_hash(contents)
            display_hash(hash_value)

        except FileNotFoundError:
            print("File not found.")

        except PermissionError:
            print("Permission denied. Unable to read this file.")

        replay = input("Would you like to check another file? (yes/no): ")
        if replay.strip().lower() != "yes":
            print("Thank you for checking!")
            break

if __name__ == "__main__": 
    main()