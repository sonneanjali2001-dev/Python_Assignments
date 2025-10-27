##Write a program to find the power of a number without using ** (using repeated multiplication).
# Program to calculate power using repeated multiplication

base = int(input("Enter the base number: "))
exponent = int(input("Enter the exponent: "))

result = 1

# Multiply base exponent times
for _ in range(exponent):
    result *= base

print(f"{base} raised to the power {exponent} is: {result}")
