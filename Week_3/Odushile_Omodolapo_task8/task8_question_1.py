# Task 1: 
num1 = int(input("Enter first number: ")) # 10
num2 = int(input("Enter first number: ")) # 20

print(f"{num1} == {num2} : {num1 == num2}") # Output: 10 == 20 : False

# For the first output, the first number is not the same as the second, hence the the output is false.

print(f"{num1} != {num2} : {num1 != num2}") # Output: True
# num1 = 35, num2 = 45. Hence the output can be considered to be True since 35 is not equal to 45

print(f"{num1} > {num2} : {num1 > num2}") # Output: False
# num1 = 34, num2 = 43. Hence the output can be considered to be False, since 34 is not greater than 43

print(f"{num1} < {num2} : {num1 < num2}") # Output: True
# num1 = 34, num2 = 43. Hence the output can be considered to be True, since 43 is greater than 34

# Give 3 usecases or scenarios where you can apply the program below.
# Usecases or where scenarios where the program above can be used:
# 1. Data Filtering: Comparison operations are used to filter data in lists, dictionaries, or other data structures.

# Sorting: Comparison operations used to sort data in lists or other data structures.

# Conditional Statements: Comparison operations are used in conditional statements (if/else).

# Write the code for one of the use cases.
# Collecting unique visitors to an event 
visitors = set()
#Adding visitors
visitors.add("Seyi")
visitors.add("Tinubu")
print("Visitors:", visitors)

name = "Seyi"
if name in visitors:
    print(f"{name} attended the event.")
else:
    print (f"{name} did not attend the event.")
