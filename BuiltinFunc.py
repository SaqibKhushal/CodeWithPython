# Task: Age in Months Calculator
# Write a Python program that takes the user's age in years as input, converts it to an integer, checks the type, and then calculates and prints their age in months.
# Concepts Used:
# input() → returns a string
# int() → used for typecasting
# type() → used to check the data type
# f-string → for formatted output

# Age in Months Calculator

# Take input from user (default input is string)
age_in_years = input("Enter your age in years: ")

# Show type before typecasting
print("Before typecasting:", type(age_in_years))

# Typecast to integer
age_in_years = int(age_in_years)

# Show type after typecasting
print("After typecasting:", type(age_in_years))

# Calculate age in months
age_in_months = age_in_years * 12

# Display result
print(f"Your age in months is: {age_in_months}")


