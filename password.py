while True:
    password = input("Enter your password: ")
    if password.isalnum():
        break
print("Your password is: " + password)