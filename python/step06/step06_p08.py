# Name: Adam Gavel
# Date: 12/11/2026
# Program Name: Highest temperature

temps = [61, 58, 67, 72, 64, 59, 70]

highest = temps[0]

for i in range(len(temps)):
    if temps[i] > highest:
        highest = temps[i]

print("Highest:", highest)