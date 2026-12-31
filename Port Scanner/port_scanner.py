import socket # Imported libraries
import ipaddress
import errno

def user_ip(): # Ask the user for a target IP address or hostname
    choice = (input("Please enter your target IP address: ")).strip()
    return choice

def validate_ip(ip): # Validate the IP address and port numbers
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

def tcp_connection(ip): # Create a TCP socket and attempt a connection
    port_check = [22, 53, 80, 443, 445, 3389]

    for port in port_check:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect((ip, port))
            if result == 0:
                print(f"Port {port} on {ip}: Connection successful")
            elif result == errno.ECONNREFUSED:
                print(f"Port {port} on {ip}: Connection refused (Code: {result})")
            elif result == errno.ETIMEDOUT:
                print(f"Port {port} on {ip}: Connection timed out (Code: {result})")
            elif result == errno.EWOULDBLOCK:
                print(f"Port {port} on {ip}: Connection incomplete or pending (Code: {result})")
            else:
                print(f"Port {port} on {ip}: Unexpected error (Code: {result})")

def display_results(): # Display the scan results
    pass

def connection_errors(): # Handle connectin errors and timeouts
    pass

def main(): # Main function to run the scanner and allow another scan
    while True:
        ip = user_ip()
        print(f"The IP address you entered is: {ip}")

        if validate_ip(ip):
            print("Valid IP address")
            tcp_connection(ip)
        else:
            print("Invalid IPv4 address")
    

        replay = input("Would you like to check another IP address? (yes/no): ")
        if replay.strip().lower() != "yes":
            print("Thank you for checking!")
            break

if __name__ == "__main__":
    main()