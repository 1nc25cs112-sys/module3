while True:
    age=input("Enter your age: ")
    if age.isdecimal():
        break
print("Your age is: " + age)