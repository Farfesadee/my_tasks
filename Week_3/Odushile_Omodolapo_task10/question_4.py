# 4: Fruit Collector

# Ask the user to enter 5 favorite fruits.
try: 
        print("\n\t===Enter 5 Fruits===")
        fruit_1 = input("1. ")
        fruit_2 = input("2. ")
        fruit_3 = input("3. ")
        fruit_4 = input("4. ")
        fruit_5 = input(". ")

        # Store them in a set.
        fruits = set()

        # If a fruit is entered twice, display a warning.
        for fruit in [fruit_1, fruit_2, fruit_3, fruit_4, fruit_5]:
            if fruit in fruits: 
                raise ValueError("You cannot enter the same fruit more than once.") 
            elif fruit.isnumeric(): 
                raise ValueError("You cannot enter name of fruit in digits.")
            else:
                fruits.add(fruit)
except ValueError as e: 
        print("\nError", e) 
        print("\nList of fruits: ", ", " .join(fruits))