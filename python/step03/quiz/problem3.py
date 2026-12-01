# Name: Adam Gavel
# Date: 12/1/2026
# Program Name: Roller coaster
# Description: Asks rider's height in inches, and their age. Responds accordingly

height = int(input("Height in inches: "))
age = int(input("Age: "))

if height >= 48 and age >= 10:
    print("You can ride!")
else:
    print("Sorry, you cannot ride.")