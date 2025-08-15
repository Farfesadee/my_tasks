# Task 1: Student Bio Data Storage 
# Collecting student bio-data like (name, age, gender, courses)
student_bio_data = {} # Storing user bio-data in a dictionary
student_bio_data["Name"] = input("Enter your name: ")
student_bio_data["Age"] = input("Enter your age: ")
student_bio_data["Gender"] = input("Gender: ")
student_bio_data["Courses"] = input("Enter your courses (comma-separated): ")

student_bio_data["Courses"] = student_bio_data["Courses"].split(',') # Storing courses in a list

# Displaying the bio-data
print("\nStudent Bio-Data")
print(f"Name:   \t{student_bio_data["Name"]}")
print(f"Age:    \t{student_bio_data["Age"]}") 
print(f"Gender: \t{student_bio_data["Gender"]}")
print(f"Courses: \t{student_bio_data["Courses"]}")
