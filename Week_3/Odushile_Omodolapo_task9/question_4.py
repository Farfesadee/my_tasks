# 4: Fruit Collector

# Ask the user to enter 5 favorite fruits.
print("\n\t===Enter 5 Fruits===")
fruit_1 = input("1. ")
fruit_2 = input("2. ")
fruit_3 = input("3. ")
fruit_4 = input("4. ")
fruit_5 = input("5. ")

# Store them in a set.
fruits = set()

# If a fruit is entered twice, display a warning.
for fruit in [fruit_1, fruit_2, fruit_3, fruit_4, fruit_5]:
    if fruit in fruits:
        print(f"\nWarning: {fruit} already exists")
    else:
        fruits.add(fruit)

print("\nList of fruits: ", ", " .join(fruits))