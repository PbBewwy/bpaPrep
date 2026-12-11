# Name: Adam Gavel
# Date: 12/11/2026
# Program Name: Lowest and which day

temps = [61, 58, 67, 72, 64, 59, 70]

lowest = temps[0]
lowest_num = 0

for i in range(len(temps)):
    if temps[i] < lowest:
        lowest = temps[i]
        lowest_num = i + 1

print(f"Lowest: {lowest} on day {lowest_num}")