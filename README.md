# BMI Calculator

A beginner-level command-line program in Python that calculates Body Mass Index (BMI) from a person's weight and height, and shows which category it falls into.

## Features

- Takes weight in kilograms and height in meters
- Calculates BMI, rounded to 2 decimal places
- Shows the BMI category
- Rejects non-numeric, zero and negative values with a clear message, then asks again
- Lets you calculate again without restarting

## BMI formula and categories

`BMI = weight / (height * height)`

| Category    | BMI            |
|-------------|----------------|
| Underweight | Below 18.5     |
| Normal      | 18.5 – 24.9    |
| Overweight  | 25 – 29.9      |
| Obese       | 30 or above    |

Values between two ranges belong to the lower one. For example, 24.95 is Normal because it is below 25.

## Installation

1. Install [Python 3.6 or later](https://www.python.org/downloads/).
2. Download this repository (**Code > Download ZIP**) and extract it, or clone it with Git.

There is nothing else to install. The program uses only Python's standard library, so no `requirements.txt` is needed.

## How to run

Open a terminal in the project folder and run:

```
python main.py
```

On macOS or Linux, you may need `python3` instead of `python`.

## Sample output

```
=== BMI Calculator ===

Enter your weight in kilograms: abc
Invalid input. Please enter a number, for example 1.75.

Enter your weight in kilograms: -70
Invalid input. The value must be greater than zero.

Enter your weight in kilograms: 70
Enter your height in meters (e.g. 1.75): 1.75

Your BMI is: 22.86
Category: Normal

Calculate again? (yes/no): yes

Enter your weight in kilograms: 95
Enter your height in meters (e.g. 1.75): 1.7

Your BMI is: 32.87
Category: Obese

Calculate again? (yes/no): no

Thank you for using the BMI Calculator. Goodbye!
```

## Test cases

Run the automated tests with:

```
python -m unittest -v
```

You can also check these by hand:

| Weight | Height | Expected result                       |
|--------|--------|---------------------------------------|
| 50     | 1.75   | 16.33, Underweight                    |
| 70     | 1.75   | 22.86, Normal                         |
| 80     | 1.75   | 26.12, Overweight                     |
| 95     | 1.7    | 32.87, Obese                          |
| abc    | –      | "Please enter a number", asks again   |
| 0      | –      | "Must be greater than zero", asks again |
| -70    | –      | "Must be greater than zero", asks again |
| 70     | 0      | "Must be greater than zero", asks again |

## Project structure

```
main.py        The BMI Calculator program
test_main.py   Automated tests
README.md      Project documentation
```

## Note

BMI is a general screening measure for adults. It is not a medical diagnosis.
