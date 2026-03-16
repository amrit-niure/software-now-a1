# Group Name: DAN/EXT 25
# Group Members:

def check_password_strength():
    """Classify password strength based on assignment rules."""
    password = input("Enter a password to check its strength: ").strip()
    length = len(password)

    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)

    if length > 10 and has_digit and has_upper:
        print("Strong password")
    elif 6 <= length <= 10 and has_digit:
        print("Medium password")
    else:
        print("Weak password")


if __name__ == "__main__":
    check_password_strength()