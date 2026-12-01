# Name: Adam Gavel
# Date: 12/1/2026
# Program Name: Ticket Price
# Description: Asks for age. Under 12 pays $5. 65 and older pays $6. Everyone else pays $10.

age = int(input("Age: "))

if age < 12:
    print("Ticket price: $5")
elif age >= 65:
    print("Ticket price: $6")
else:
    print("Ticket price: $10")