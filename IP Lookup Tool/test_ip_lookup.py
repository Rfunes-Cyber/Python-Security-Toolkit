import requests #Imported library
from ip_address_lookup import validate_ip, lookup_ip #This imports the 2 functions located in my main python file


def test_valid_public_ip(): #Verify that a valid public IP return True
    assert validate_ip("8.8.8.8") is True


def test_valid_private_ip(): #Verify that a valid private IP returns True
    assert validate_ip("192.168.1.1") is True


def test_invalid_ip(): #Verify that an incorrectly formatted IP returns False
    assert validate_ip("256.1.1.1") is False


def test_invalid_text(): #Verify that regular text is rejected as an IP address
    assert validate_ip("hello") is False


def test_lookup_timeout(monkeypatch): #This function will test how the program handles an API timeout
    def fake_get(url, timeout): #This nested function will act as a simulated requests.get()
        raise requests.exceptions.Timeout("Simulated timeout") #This will deliberately trigger an exception with a fake error message
    
    monkeypatch.setattr("ip_address_lookup.requests.get", fake_get) #This is telling pytest to replace requests.get with fake_get function
    result = lookup_ip("8.8.8.8")
    assert result is None

def test_lookup_http_error(monkeypatch): #This function will test how the program handles an HTTP error
    def fake_get(url, timeout): #This nested function will act as a simulated requests.get()
        raise requests.exceptions.HTTPError("503 Service Unavailable") #This will deliberately trigger an exception with a fake error message

    monkeypatch.setattr("ip_address_lookup.requests.get", fake_get)
    result = lookup_ip("8.8.8.8")
    assert result is None