#Write a program to compute the total bill for buying multiple items (quantity × price).
n = int(input("Enter the number of items: "))
total_bill = 0

for i in range(n):
    quantity = int(input(f"Enter quantity {i+1}: "))
    price = int(input(f"Enter price {i+1}: "))
    total_bill += quantity * price

print(f"\nTotal bill: ₹{total_bill}")