# Name: Adam Gavel
# Date: 12/11/2026
# Program Name: Total and average

prices = [4.99, 12.50, 3.25, 8.00]

total = 0

for i in range(len(prices)):
    total += prices[i]

print(f"Total: ${total:.2f}")
average = total / len(prices)
print(f"Average: ${average:.2f}")