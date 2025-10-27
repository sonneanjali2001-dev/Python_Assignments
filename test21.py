##Write a program to calculate the total salary given basic, HRA (10%), and DA (5%).
basic_salary=float(input("basic salary"))
hra=0.10*basic_salary
da=0.5*basic_salary
total_salary=basic_salary+hra+da
print("the HRA is",hra)
print("the da is",da)
print("the total salary is",total_salary)