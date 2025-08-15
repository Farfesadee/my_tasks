# Task 4. Tuple Unpacking
print("\tUser's Details") # Ask a user for their:
first_name = input("What is your name?: ") #  name
age = input("How old are you?: ") # age
fav_color = input("What is your favourite color?: ") # favorite color
home_town = input("Where is your home town?: ") # home town

user_details = (first_name, age, fav_color, home_town) # Store them in a tuple

print("\nUser Details") # Print and use escape sequence to align each piece of information nicely
print(f"First Name: {first_name}\nAge: {age}\nFavorite Color: {fav_color}\nHome Town: {home_town}")
