# BPA 355 Python — Functions Build: Car Wash Fundraiser

**Time: 60 minutes. Individual. Contest conditions — local IDE only, no online interpreters, no AI.**

This build uses only Steps 1–5: input, math, money formatting, constants, `if`/`elif`/`else`, `while` and `for` loops, and functions. **No lists, no files, no `try`/`except`.** It is the same shape as a real regional (menu → validated input → calculations → formatted report), just without the parts you have not learned yet.

## Setup (do this exactly — it's graded)

1. In your `bpaPrep` repo, make a folder named `python_carwash`.
2. Inside it, create **`CarWash.py`**. All your code goes in this one file. (Start from `CarWash_starter.py` and rename it.)
3. Put your Contestant ID in the **header comment** at the top of the file.
4. Keep the constants from the starter file. Use them in your code instead of typing the numbers.

```python
BASIC_PRICE = 8.00
DELUXE_PRICE = 12.00
ULTIMATE_PRICE = 18.00
TIRE_SHINE_PRICE = 3.00
MEMBER_DISCOUNT = 0.10
FUNDRAISING_GOAL = 250.00
```

## The scenario

Your club is running a car wash to raise $250. Each car picks a wash package, can add tire shine for $3.00, and club member families get 10% off. Your program records each car, shows progress toward the goal, and prints a report at the end of the day.

## Required functions

Use these **exact** names and parameters.

| Function | What it does |
|---|---|
| `print_menu()` | Prints a blank line and then the menu. Returns nothing. |
| `get_whole_number(prompt, low, high)` | Asks the `prompt`. While the number is below `low` or above `high`, prints `Please enter a whole number from <low> to <high>.` and asks again. **Returns** the good number. |
| `ask_yes_no(prompt)` | Asks the `prompt`. Accepts `y`, `Y`, `n`, or `N`. On anything else, prints `Please type y or n.` and asks again. **Returns** `True` for y and `False` for n. |
| `package_name(choice)` | **Returns** `Basic`, `Deluxe`, or `Ultimate` for 1, 2, or 3. |
| `package_price(choice)` | **Returns** the price constant for 1, 2, or 3. |
| `calculate_car_total(price, tire_shine, member)` | Starts with the price. Adds `TIRE_SHINE_PRICE` if `tire_shine` is `True`. Then, if `member` is `True`, takes 10% off that amount. **Returns** the total. |
| `format_money(amount)` | **Returns** text like `$15.00`. |
| `record_car(car_number)` | Asks the questions for one car, prints the car's line, and **returns** the car's total. (See Requirement 2.) |
| `progress_bar(total_raised)` | **Returns** a 10-mark bar like `[##........]`. (See Requirement 3.) |
| `show_progress(cars, total_raised)` | Prints the progress lines. Returns nothing. |
| `end_day(cars, total_raised, biggest_total, biggest_car)` | Prints the end-of-day report. Returns nothing. |
| `main()` | Keeps the day's totals and runs the menu loop. |

Functions that **calculate** something must `return` it and must not print. Functions that **show** something print.

## Requirement 1 — Menu

`main` repeats this until the user picks 3:

```

===== CAR WASH FUNDRAISER =====
1. Wash a car
2. Show progress
3. End the day
Choose an option (1-3):
```

- Use `get_whole_number` for the choice, with 1 and 3 as the limits.
- `main` keeps four values for the day: cars washed, total raised, the biggest single car total, and which car number that was. Set them before the loop.

## Requirement 2 — Option 1: Wash a car

1. `main` adds 1 to the car count and calls `record_car` with the new count.
2. `record_car` prints the three packages with their prices, then asks:
   - `Choose a package (1-3): ` (use `get_whole_number`)
   - `Add tire shine for $3.00? (y/n): ` (use `ask_yes_no`, and build the price in the prompt with `format_money`)
   - `Club member family? (y/n): ` (use `ask_yes_no`)
3. It prints one line for the car. Start with the package name, then add `, tire shine` and `, member discount` only if they apply:

   ```
   Car 1: Deluxe, tire shine -> $15.00
   Car 2: Ultimate, tire shine, member discount -> $18.90
   Car 3: Basic -> $8.00
   ```

4. It returns the car's total. Back in `main`, add it to the total raised. If it is **bigger** than the biggest total so far, save the total **and** the car number. If two cars tie, the first one stays the biggest.

## Requirement 3 — Option 2: Show progress

- If no cars have been washed, print `No cars washed yet.` and nothing else.
- Otherwise print:

  ```
  --- Progress ---
  Cars washed:     2
  Total raised:    $33.90
  Average per car: $16.95
  Goal:            $250.00
  Progress:        [#.........] 13%
  ```

- **The bar:** each `#` is 10% of the goal. Marks filled = `int(total_raised / FUNDRAISING_GOAL * 10)`, but never more than 10. Build the bar with a `for` loop that runs 10 times, adding `#` for a filled mark and `.` for an empty one, inside `[` and `]`.
- **The percent:** `int(total_raised / FUNDRAISING_GOAL * 100)`. It can go over 100%.

## Requirement 4 — Option 3: End the day

Print `===== END OF DAY REPORT =====`, then:

- If no cars were washed, print `No cars were washed today.`
- Otherwise print the report. The last line depends on whether the goal was reached.

  ```
  Cars washed:     2
  Total raised:    $33.90
  Average per car: $16.95
  Biggest car:     Car 2 ($18.90)
  Goal:            $250.00
  Still needed:    $216.10
  ```

  If the total is **at least** the goal, the last line is instead:

  ```
  Goal reached! Over by $44.00.
  ```

Then `main` prints `Goodbye!` and the program ends.

## Sample run (exact)

This is **one run** of the program, from start to finish. It is split into pieces here so you can see what each part is doing. The user's answers are shown after each prompt. Your output must match exactly, including the blank line before every menu.

**1. The program starts. The user picks 2 before any cars are washed.**

```

===== CAR WASH FUNDRAISER =====
1. Wash a car
2. Show progress
3. End the day
Choose an option (1-3): 2
No cars washed yet.
```

**2. The user washes Car 1: Deluxe with tire shine, not a member.**

```

===== CAR WASH FUNDRAISER =====
1. Wash a car
2. Show progress
3. End the day
Choose an option (1-3): 1
1. Basic ($8.00)
2. Deluxe ($12.00)
3. Ultimate ($18.00)
Choose a package (1-3): 2
Add tire shine for $3.00? (y/n): y
Club member family? (y/n): n
Car 1: Deluxe, tire shine -> $15.00
```

$12.00 + $3.00 tire shine = $15.00.

**3. The user washes Car 2 and makes two typing mistakes.** `5` is not a package, so it asks again. `Y` (capital) counts as yes. `maybe` is not y or n, so it asks again.

```

===== CAR WASH FUNDRAISER =====
1. Wash a car
2. Show progress
3. End the day
Choose an option (1-3): 1
1. Basic ($8.00)
2. Deluxe ($12.00)
3. Ultimate ($18.00)
Choose a package (1-3): 5
Please enter a whole number from 1 to 3.
Choose a package (1-3): 3
Add tire shine for $3.00? (y/n): Y
Club member family? (y/n): maybe
Please type y or n.
Club member family? (y/n): y
Car 2: Ultimate, tire shine, member discount -> $18.90
```

$18.00 + $3.00 tire shine = $21.00. 10% off $21.00 is $2.10. $21.00 − $2.10 = **$18.90**.

**4. The user checks progress.**

```

===== CAR WASH FUNDRAISER =====
1. Wash a car
2. Show progress
3. End the day
Choose an option (1-3): 2
--- Progress ---
Cars washed:     2
Total raised:    $33.90
Average per car: $16.95
Goal:            $250.00
Progress:        [#.........] 13%
```

$15.00 + $18.90 = $33.90. $33.90 ÷ 2 cars = $16.95. $33.90 is 13% of $250, so 1 of the 10 marks is filled.

**5. The user types 0 by mistake, then ends the day.**

```

===== CAR WASH FUNDRAISER =====
1. Wash a car
2. Show progress
3. End the day
Choose an option (1-3): 0
Please enter a whole number from 1 to 3.
Choose an option (1-3): 3
===== END OF DAY REPORT =====
Cars washed:     2
Total raised:    $33.90
Average per car: $16.95
Biggest car:     Car 2 ($18.90)
Goal:            $250.00
Still needed:    $216.10
Goodbye!
```

$250.00 − $33.90 = $216.10 still needed.

## Test these too

- Pick **3** right away with no cars. The report says `No cars were washed today.` and then `Goodbye!`.
- Wash 12 Ultimate cars with tire shine and no discount ($252.00). The bar is full (`[##########]`), the percent is 100%, and the report says `Goal reached! Over by $2.00.`
- Wash enough to go over $250 by a lot. The bar stays at 10 marks, but the percent goes past 100%.
- Type `N` (capital) for a yes/no question. It counts as no.
- Wash two cars that pay the same amount. The **first** one stays the biggest car.

## Development standards (graded in Source Code Review)

- Header comment with Contestant ID, program name, and description.
- snake_case naming, consistent throughout.
- Every function has a comment or docstring with its **purpose, parameters, and return value**.
- **Input / Processing / Output comments** on each major block.
- Use the constants. No typed-in prices or goal amounts in your functions.
- **`#SC` comment flags** on the line above these five functions. Graders use the flags to find the code. No flag, no credit.
  - `#SC1 get_whole_number`
  - `#SC2 calculate_car_total`
  - `#SC3 record_car`
  - `#SC4 progress_bar`
  - `#SC5 end_day`
- All code that runs is inside functions. The file ends with:

  ```python
  if __name__ == "__main__":
      main()
  ```

## Scoring (100 points)

| Part | Points |
|---|---:|
| Setup: file name, folder, header comment, constants used | 5 |
| Requirement 1: menu loop and `get_whole_number` | 15 |
| `ask_yes_no` (accepts capitals, re-asks on bad input, returns True/False) | 10 |
| `package_name`, `package_price`, `calculate_car_total`, `format_money` | 15 |
| Requirement 2: `record_car` prompts, car line, biggest car tracking | 15 |
| Requirement 3: `show_progress` and `progress_bar` | 15 |
| Requirement 4: `end_day` report, both endings | 15 |
| Development standards | 10 |
| **Total** | **100** |

## Assumptions you may make

- When the program asks for a number, the user types a whole number (not letters or decimals). Handling letters needs `try`/`except`, which is Step 10.
- Money is shown with a `$` and 2 decimal places everywhere.
- The program does not need to save anything to a file.

**A starter file is provided (`CarWash_starter.py`). It runs as-is. If your program does not run when time is up, the Program Execution section scores zero — always keep a runnable version.**

## Turn it in

1. Push `CarWash.py` to `bpaPrep/python_carwash` with GitHub Desktop.
2. Turn in the link on the Classroom assignment.
