# Name: Adam Gavel
# Date: 12/11/2026
# Program Name: Average with a function

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
numbers2 = [52, 724, 752, 25, 27, 254]

def average(numbers):
    temp_average = 0

    for i in range(len(numbers)):
        temp_average += numbers[i]
    temp_average /= len(numbers)
    return temp_average

print("Quiz average:", average(numbers))
print("Test average:", average(numbers2))