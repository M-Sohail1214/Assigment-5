# Function to check password strength
def check_password(password):
    if len(password) < 8:
        return False
    if not any(ch.isdigit() for ch in password):
        return False
    if not any(ch.isupper() for ch in password):
        return False
    
    return True

while True:
    pwd = input("Enter a password: ")
    if check_password(pwd):
        print("Strong password set successfully!")
        break
    else:
        print("Weak password. Must be at least 8 characters, contain a digit, and an uppercase letter. Try again.\n")
