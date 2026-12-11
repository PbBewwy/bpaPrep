# Name: Adam Gavel
# Date: 12/11/2026
# Program Name: Count the passing scores

scores = [88, 64, 92, 71, 55, 79, 100]

number = 0

for i in range(len(scores)):
    if scores[i] > 70:
        number += 1

print(f"{number} of {len(scores)} are passing.")