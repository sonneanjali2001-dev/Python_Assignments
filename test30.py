##Write a program to find the number of digits in an integer using arithmetic operators only.
# Program to count digits using arithmetic operators only

num = int(input("Enter an integer: "))
count = 0
temp = abs(num)  # Handle negative numbers

if temp == 0:
    count = 1
else:
    while temp > 0:
        temp = temp // 10  # Remove last digit
        count += 1

print(f"Number of digits in {num} is: {count}")
