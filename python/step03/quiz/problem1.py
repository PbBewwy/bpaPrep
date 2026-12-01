# Name: Adam Gavel
# Date: 12/1/2026
# Program Name: Overtime
# Description: Asks for the hours worked this week. If hours are more than 40, overtime. Otherwise, no overtime.

hoursworked = int(input("Hours worked: "))

if hoursworked > 40:
    print("Overtime.")
else:
    print("No overtime.")