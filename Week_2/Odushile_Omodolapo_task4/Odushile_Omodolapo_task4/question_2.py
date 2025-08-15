# Task 2: Shopping List Manager
empty_list = [] # Create an empty list
list_1 = input("Enter your first shopping item: ") # Ask user to enter their first shopping item
list_2 = input("Enter your second shopping item: ") # Ask user to enter their second shopping item
list_3 = input("Enter your third shopping item: ") # Ask user to enter their first shopping item

# Add the above to the list
empty_list.append(list_1)
empty_list.append(list_2)
empty_list.append(list_3)
print(", ".join(empty_list))
