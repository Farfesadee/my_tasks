# Tuple Practice

# Task 1: Create and Display
print("Enter your favorite Nigerian dishes one at a time.")
favorite_dish_1 = input("First favorite dish: ")
favorite_dish_2 = input("Second favorite dish: ")
favorite_dish_3 = input("Third favorite dish: ")

dish = (favorite_dish_1, favorite_dish_2, favorite_dish_3) # Store them in a tuple called dish
print(dish) # Print the tuple in a single line, separating items with comma
print("\n".join(dish)) # Use the \n escape sequence to print each dish on anew line