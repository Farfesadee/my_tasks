# Task 5: Student Score Tracker
empty_list_1 = []
empty_list_2 = []

name_1 = input("Enter first student name: ") # Ask for three student names
name_2 = input("Enter second student name: ")
name_3 = input("Enter third student name: ")

score_1 = input("Input first student's score: ") # Ask for the scores of the three students
score_2 = input("Input second student's score: ")
score_3 = input("Input third student's score: ")

empty_list_1.append(name_1) # Store the results in two lists (one for names, one for scores)
empty_list_1.append(name_2)
empty_list_1.append(name_3)

empty_list_1.append(score_1)
empty_list_1.append(score_2)
empty_list_1.append(score_3)

print("Name\tScore") # Print a formatted output showing Name - Score, aligned neatly
print(f"{name_1}  \t {score_1}")
print(f"{name_2}  \t {score_2}")
print(f"{name_3}  \t {score_3}")

