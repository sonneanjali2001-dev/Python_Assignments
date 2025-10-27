##Write a program to calculate the total cost of items after GST (Goods and Services Tax).
# Program to calculate total cost after GST

price = float(input("Enter the original price of the item: ₹"))
gst_rate = float(input("Enter GST rate (in %): "))

gst_amount = (price * gst_rate) / 100
total_cost = price + gst_amount

print(f"GST Amount: ₹{gst_amount:.2f}")
print(f"Total Cost after GST: ₹{total_cost:.2f}")