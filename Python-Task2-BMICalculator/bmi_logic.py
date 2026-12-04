"""BMI calculation, classification and input validation."""

import math


def parse_number(text, name, minimum, maximum):
    """Turn user input into a number within a sensible range."""
    try:
        value = float(text)
    except ValueError:
        raise ValueError(f"{name} must be a number.") from None

    if not math.isfinite(value) or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be between {minimum} and {maximum}.")

    return value


def calculate_bmi(weight_kg, height_m):
    """Return BMI rounded to 2 decimal places."""
    return round(weight_kg / height_m ** 2, 2)


def classify_bmi(bmi):
    """Return the category for a BMI value."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


if __name__ == "__main__":
    try:
        weight = parse_number(input("Weight (kg): "), "Weight (kg)", 2, 500)
        height = parse_number(input("Height (m): "), "Height (m)", 0.5, 3)
        result = calculate_bmi(weight, height)
        print(f"BMI: {result:.2f} ({classify_bmi(result)})")
    except ValueError as error:
        print(f"Error: {error}")