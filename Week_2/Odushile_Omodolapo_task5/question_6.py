# Task 6. Attendance Tracker.
days = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday") # Store the days of the week in a tuple
months = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December") # Store the months of the year in a tuple 

print("\tUser Details") # # Ask the user to enter their
student_name = input("What is your name?: ") # name
gender = input("What is your gender?: ") # gender
course_track = input("What is your course track?: ") # Course Track
month_number = int(input("Enter the current month number: ")) # Month number
day_number = int(input("Enter current day of the week number: ")) # Current day number

# Display
print("\tUser Details")
print(student_name)
print(gender)
print(course_track)
print(f"{months[month_number -1]}")
print(f"{days[day_number -1]}")
