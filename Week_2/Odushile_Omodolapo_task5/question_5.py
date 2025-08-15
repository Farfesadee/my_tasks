# Task 5. Modify Tuple Indirectly
print("\tShopping List")
print("Write any three items for shopping") # Ask the user to enter three items for shopping
item_1 = input("1. ") 
item_2 = input("2. ")
item_3 = input("3. ")

shopping_list = (item_1, item_2, item_3) # Store it in a tuple shopping_list

lst = list(shopping_list) # Convert it to a list

print("Add two more other items to your shopping list.") # Ask user for two items to add
item_4 = input("4. ")
item_5 = input("5. ")

lst.append(item_4)
lst.append(item_5)

shopping_list = tuple(lst) # Convert back to tuple

print(" | ".join(shopping_list)) # Display Items
