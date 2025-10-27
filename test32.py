# Check if a number is an Armstrong number using arithmetic operators only

num = int(input("Enter a number: "))
temp = num
count = 0

# Count digits
n = temp
if n == 0:
    count = 1
else:
    while n > 0:
        n = n // 10
        count += 1

# Calculate Armstrong sum
temp = num
armstrong_sum = 0

while temp > 0:
    digit = temp % 10
    power = 1
    for _ in range(count):
        power *= digit
    armstrong_sum += power
    temp = temp // 10

# Check and print result
if armstrong_sum == num:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is NOT an Armstrong number.")