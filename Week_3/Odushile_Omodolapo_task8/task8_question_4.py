# Task 4: Student Record

# Create an empty dictionary called student
student = {}

# Ask the user to input their name and age, then store them in the dicitionary.
name = input("Enter your name: ")
age = int(input("Enter your age: "))

student = { "Name": name,
           "Age": age
           }

# Add a list of scores to the to the dictionary.
scores = [40, 50, 60, 70]

# Use a comparison opertor to check if the student has passed (average score >= 50). Save the result (True/False) in the dictionary under the key "passed".
average_score = (40 + 50 + 60 + 70)/4
print(average_score >= 55) # True (Passed)
passed = (average_score >= 55)

# Use logical operator to check if the student is a teenager (age between 13 and 19). Save the result as "teenager"
teenager = (age > 12) and (age < 20)

# Print out the complete record
print(f"\nStudent Record:\nName: {name}\nAge: {age}\nScores: {scores}\nPassed: {passed}\nTeenager: {teenager}")