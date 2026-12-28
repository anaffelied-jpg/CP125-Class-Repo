# Lab 01 Exercise 3: Secure Vault System
def validate_entry(name, pin):
    if name == "Director" and pin == 1122:
        return True
    elif name == "Security" and pin == 9900:
        return True
    return False

#test 1 :
print(validate_entry("Director", 1122))  # Expected output: True
print(validate_entry("Director", 9900))  # Expected output: False
print(validate_entry("director", 1122))  # Expected output: False