import sys
import pyperclip

password = {
    'email': 'mailpass@2007',
    'blog': 'blogpass@2007',
    'luggage': '1234'
}

if len(sys.argv) < 2:
    print("Usage: python pwl.py <account>")
    print("Available accounts:", list(password.keys()))
    sys.exit()

account = sys.argv[1]

if account == 'list':
    print("Available accounts:", list(password.keys()))
    sys.exit()

if account in password:
    password_value = password[account]

    if password_value == '1234':
        print("Warning: The password for this account is weak.")

    try:
        pyperclip.copy(password_value)
        print(f"Password for {account} has been copied to clipboard.")
    except Exception:
        print("⚠ Clipboard not working.")
        print(f"Password for {account} is: {password_value}")
else:
    print(f"No password found for account: {account}")