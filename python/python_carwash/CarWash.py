# Contestant ID: Adam Gavel
# Program: Car Wash Fundraiser
# Description: 

# Prices and settings (named constants)
BASIC_PRICE = 8.00
DELUXE_PRICE = 12.00
ULTIMATE_PRICE = 18.00
TIRE_SHINE_PRICE = 3.00
MEMBER_DISCOUNT = 0.10
FUNDRAISING_GOAL = 250.00

def package_price(choice):
    if choice == 1:
        return BASIC_PRICE
    if choice == 2:
        return DELUXE_PRICE
    if choice == 3:
        return ULTIMATE_PRICE

def get_whole_number(prompt, low, high):
    int_input = int(input(prompt))
    while int_input > high or int_input < low:
        print(f"Please enter a whole number from {low} to {high}.")
        int_input = int(input(prompt))
    return int_input

def package_name(choice):
    if choice == 1:
        return "Basic"
    elif choice == 2:
        return "Deluxe"
    elif choice == 3:
        return "Ultimate"
    else:
        return("N/A")

def ask_yes_no(prompt):
    answer = input(prompt)
    while answer.lower() != "y" and answer.lower() != "n":
        print("Please type y or n.")
        answer = input(prompt)

    if answer.lower() == "y":
        return True
    elif answer.lower() == "n":
        return False
    else:
        return "error"

def calculate_car_total(price, tire_shine, member):
    total = price
    if tire_shine:
        total += TIRE_SHINE_PRICE
    if member:
        total = total * 0.90
    return total

def format_money(amount):
    return f"${amount:.2f}"

def progress_bar(total_raised):
    marks_filled = int(total_raised / FUNDRAISING_GOAL * 10)
    percent = total_raised / FUNDRAISING_GOAL
    bar = "["
    for i in range(10):
        if i < marks_filled:
            bar += "#" 
        else:
            bar += "."
    bar += f"] {percent:%}"
    return bar

def print_menu():
    print()
    print("==== CAR WASH FUNDRAISER ====")
    print("1. Wash a car")
    print("2. Show Progress")
    print("3. End the day")

def record_car(car_number):
    print(f"1. Basic (${BASIC_PRICE:.2f})")
    print(f"2. Deluxe (${DELUXE_PRICE:.2f})")
    print(f"3. Ultimate (${ULTIMATE_PRICE:.2f})")
    package_chosen = get_whole_number("Choose a package (1-3): ", 1, 3)
    shine = ask_yes_no(f"Add tire shine for {format_money(TIRE_SHINE_PRICE)} (y/n): ")
    member = ask_yes_no("Club member family? (y/n): ")

    text_string = f"Car {car_number}: {package_name(package_chosen)}"
    if shine:
        text_string += ", tire shine"
    if member:
        text_string += ", member discount"
    text_string += f" -> ${calculate_car_total(package_price(package_chosen), shine, member):.2f}"
    print(text_string)
    return calculate_car_total(package_price(package_chosen), shine, member)

def show_progress(cars, total_raised):
    print("--- Progress ---")
    print(f"Cars washed:\t{cars}")
    print(f"Total raised:\t${total_raised:.2f}")
    average = total_raised / cars
    print(f"Average per car: ${average:.2f}")
    print(f"Goal:\t\t${FUNDRAISING_GOAL:.2f}")
    print(f"Progress:\t{progress_bar(total_raised)}")

def end_day(cars, total_raised, biggest_total, biggest_car):
    print("==== END OF DAY REPORT ====")
    print(f"Cars washed:\t{cars}")
    print(f"Total raised:\t${total_raised:.2f}")
    print(f"Average per car:\t${(total_raised / cars):.2f}")
    print(f"Biggest car:\tCar {biggest_car} (${biggest_total:.2f})")
    print(f"Goal:\t${FUNDRAISING_GOAL}")
    needed = FUNDRAISING_GOAL - total_raised
    if needed < 0:
        print(f"Goal reached! Over by ${total_raised - FUNDRAISING_GOAL:.2f}")
    else:
        print(f"Still needed:\t${needed:.2f}")

def main():
    cars_washed = 0
    total_raised = 0
    biggest_single_car_total = 0
    biggest_single_car_number = -1

    int_input = 5
    while int_input != 3:
        print_menu()
        int_input = get_whole_number("Choose an option (1-3): ", 1, 3)
        if int_input == 1:
            cars_washed += 1
            car = record_car(cars_washed)
            total_raised += car
            if car > biggest_single_car_total:
                biggest_single_car_total = car
                biggest_single_car_number = cars_washed

        if int_input == 2:
            if cars_washed == 0:
                print("No cars washed yet.")
            else:
                show_progress(cars_washed, total_raised)

        if int_input == 3:
            if cars_washed == 0:
                print("No cars were washed today.")
            else:
                end_day(cars_washed, total_raised, biggest_single_car_total, biggest_single_car_number)

    print("Goodbye!")


if __name__ == "__main__":
    main()