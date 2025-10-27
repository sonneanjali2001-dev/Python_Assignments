for i in range(1,11):
    print(i)
    ##Print numbers from 1 to 10 using while 
    # Initialize the counter
i = 1
while i <= 10:
    print(i)
    i += 1 
     
##Print even numbers from 1 and 20
# 1. Print even numbers between 1 and 20
print("Even numbers between 1 and 20:")
for i in range(1, 21):
    if i % 2 == 0:
        print(i)
print() 

# 2. Print odd numbers between 1 and 20
print("Odd numbers between 1 and 20:")
for i in range(1, 21):
    if i % 2 != 0:
        print(i)
print()

# 3. Print numbers from 10 to 1 using for loop
print("Numbers from 10 to 1 using for loop:")
for i in range(10, 0, -1):
    print(i)
print()

# 4. Print numbers from 10 to 1 using while loop
print("Numbers from 10 to 1 using while loop:")
i = 10
while i >= 1:
    print(i)
    i -= 1
print()

# 5. Print the first 10 multiples of 3
print("First 10 multiples of 3:")
for i in range(1, 11):
    print(3 * i)
print()

# 6. Print all numbers divisible by 5 from 1 to 50
print("Numbers divisible by 5 from 1 to 50:")
for i in range(1, 51):
    if i % 5 == 0:
        print(i)
print()

# 7. Print squares of numbers from 1 to 10
print("Squares of numbers from 1 to 10:")
for i in range(1, 11):
    print(f"{i}^2 = {i**2}")
print()

# 8. Print cubes of numbers from 1 to 10
print("Cubes of numbers from 1 to 10:")
for i in range(1, 11):
    print(f"{i}^3 = {i**3}")
##calculate the sum of numbers from 1 to 100
total = 0

# Loop through numbers from 1 to 100
for i in range(1, 101):
    total += i

# Print the result
print("The sum of numbers from 1 to 100 is:", total)
## sum of even numbers from 1 to 50
total = 0
for i in range(2,51,2):
    total += i
    print("the sum of even numbers from 1 to 50 is:",total)
    ##sum of odd numbers from 1 to 50
total = 0
for i in range(1,51,1):
    total +=i
    print("the sum of odd numbers from 1 to 50 is:",total)
    ##find the average of first 20 natural numbers
total = 0
for i in range(1, 21):
    total += i

average = total / 20
print("The average of the first 20 natural numbers is:", average)
##count how many numbers between 1 to 100 are divisible by 3
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1






### 1️ Factorial of a number


# Factorial of a number
num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact *= i

print(f"Factorial of {num} = {fact}")



###  Count digits of a number

# Count digits in a number
num = int(input("Enter a number: "))
count = 0
temp = num

while temp > 0:
    count += 1
    temp //= 10

print(f"Number of digits in {num} = {count}")

###  Sum of digits

# Sum of digits
num = int(input("Enter a number: "))
total = 0
temp = num

while temp > 0:
    total += temp % 10
    temp //= 10

print(f"Sum of digits of {num} = {total}")


###  Product of digits

# Product of digits
num = int(input("Enter a number: "))
product = 1
temp = num

while temp > 0:
    digit = temp % 10
    product *= digit
    temp //= 10

print(f"Product of digits of {num} = {product}")

###  Reverse a number (using loop)


# Reverse a number
num = int(input("Enter a number: "))
rev = 0
temp = num

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

print(f"Reversed number = {rev}")




   