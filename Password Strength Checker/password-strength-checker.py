import string # I used this to import the string.punctuation in order to check for special characters

def get_password(): # This function asks the user for their password
    password = input("Please enter a password: ")
    return password

def check_password(password): # This function does many things like: creating variables, verifying password, etc 
    has_digit = False # This variable is for digits
    has_special = False # This varibale is for special characters
    lower_count = 0
    upper_count = 0
    
   
    for char in password: # This for loop checks the users password for digits, upper case, lower case, and special character
        if char.isdigit():
            has_digit = True
        if char.isupper():
            upper_count += 1
        if char.islower():
            lower_count += 1
        if char in string.punctuation:
            has_special = True

        
    if len(password) >= 8 and has_digit and has_special and upper_count > 0 and lower_count > 0: # This checks to see if all requirements are met
        print("Your password meets all practice requirements!")
    else:
        print("Does not meet requirements!")

        if not has_digit:
            print("Missing digit")
        if not has_special:
            print("Missing special character")
        if upper_count == 0:
            print("Missing upper case letter")
        if lower_count == 0:
            print("Missing lower case letter")
        if len(password) < 8:
            print("Password is too short")
        
passwords_tested = 0 # This variable is set to 0 in order to start counting how many times the user inputs a password

while True: # This while loop creates a new variable with the value of the get_password, then runs the check_password in order to verify
    password = get_password()
    check_password(password)
    passwords_tested += 1 # This starts adding the number of times the user enters a password using the previously created variable "passwords_tested"
    print(f"Number of times tried: {passwords_tested}")

    replay = input("Would you like to test another password? (yes/no): ") # This asks the user to try again
 
    if replay.lower().strip() != "yes": # This allows the user to input either yes or no, and if no, then the program ends/breaks
        print("Thanks for trying!")
        break

