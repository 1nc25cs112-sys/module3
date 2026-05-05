#display the last four digits of a card number like **** **** **** 1234

card=input("Enter your card number: ")
print("Card number: " + "**** **** "  + card[-4:] )