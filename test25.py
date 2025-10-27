# Program to find total and average of N numbers
N = int(input("Enter how many numbers you want to input: "))
total = 0
for i in range(N):
    num = float(input(f"Enter number {i+1}: "))
    total += num
average = total / N
print(f"\nTotal of {N} numbers = {total}")
print(f"Average = {average}")