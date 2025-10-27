##Write a program to find the area of a triangle using Heron’s formula.
import math

# Triangle sides
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

# Semi-perimeter
s = (a + b + c) / 2

# Area using Heron's formula
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

print(f"Area of the triangle is: {area:.2f}")