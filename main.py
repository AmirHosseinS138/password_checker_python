SYMBOLS = set("~!@#$%^&*?;:")

def check_password(password):
    if len(password) < 8 or len(password) > 15:
        return "Password must be between 8 and 15 characters."

    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in SYMBOLS for c in password)

    if not has_upper:
        return "Password must contain at least one CAPITAL letter."
    if not has_digit:
        return "Password must contain at least one number."
    if not has_symbol:
        return "Password must contain at least one symbol (@,!,?,...)."

    return "✅ Password accepted!"

user_pass = input("Enter your password: ")
print(check_password(user_pass))
