import ipaddress #These are the imported libraries
import requests 

def get_ip_address(): #This function collects an IP address from the user
    get_ip = input("Please enter IP address: ").strip().lower()
    return get_ip

def validate_ip(ip): #This function determines whether the entered address is valid
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

def lookup_ip(ip): #This function contacts an API and retrieves the information
    url = (f"https://ipwho.is/{ip}")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() # This will raise an exception for HTTP 4xx/5xx errors
        data = response.json()

        print(f"HTTP status code: {response.status_code}")

        if data.get("success"): #This checks whether the API reports a successful lookup
            return data
        else:
            print("API lookup was unsuccessful")
            return None
        
    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")
        return None
        
def display_results(data): #This function displays the returned information clearly
    print(f"IP: {data.get('ip', 'Not available')}") #This print line displays the ip address value, otherwise will display Not available if not found
    print(f"City: {data.get('city', 'Not available')}")
    print(f"Continent: {data.get('continent', 'Not available')}")

def main(): #This main function collects input, validates the IP, and display lookup results
    while True:
        ip = get_ip_address() # This variable gets the value from the function above "get_ip_address"
        print(f"You entered IP address: {ip}")

        if validate_ip(ip): # Using the function made above, this validates whether the address entered is indeed an IP address
            print("Valid IP address")
            address = ipaddress.ip_address(ip) # This variable checks .is_global()

            if address.is_global: # This only attempts an API lookup for globally routable IP addresses
                print("Publicly reachable IP address")

                data = lookup_ip(ip)

                if data is not None: #Display results only if the API returned usable data
                    display_results(data)

            else:
                print("Private or non-global IP address")
        else:
            print ("Invalid IP address")

        replay = input("Would you like to enter another IP addresses? (yes/no): ") #This allows the user to enter multiple lookups
        if replay.lower().strip() != "yes":
            print("Thank you for your time!")
            break

if __name__ == "__main__": #This runs the program only when this file is executed directly
    main()