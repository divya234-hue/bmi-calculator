"""BMI Calculator: works out Body Mass Index from weight and height."""

import math


def get_positive_number(prompt):
    """Keep asking until the user enters a number greater than zero."""
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number, for example 1.75.")
            continue

        # float() also accepts the words "nan" and "inf", so reject them here.
        if not math.isfinite(number):
            print("Invalid input. Please enter a number, for example 1.75.")
        elif number <= 0:
            print("Invalid input. The value must be greater than zero.")
        else:
            return number


def calculate_bmi(weight, height):
    """Return the BMI rounded to 2 decimal places."""
    return round(weight / (height * height), 2)


def get_category(bmi):
    """Return the category name for a BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def ask_to_continue():
    """Return True if the user wants another calculation, otherwise False."""
    while True:
        answer = input("\nCalculate again? (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        elif answer in ("no", "n"):
            return False
        else:
            print("Please enter yes or no.")


def main():
    """Run the BMI Calculator."""
    print("=== BMI Calculator ===")

    while True:
        weight = get_positive_number("\nEnter your weight in kilograms: ")
        height = get_positive_number("Enter your height in meters (e.g. 1.75): ")

        bmi = calculate_bmi(weight, height)

        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {get_category(bmi)}")

        if not ask_to_continue():
            print("\nThank you for using the BMI Calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
