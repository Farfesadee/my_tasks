# Task 3: Online Store Cart Calculation

# Create a list of items
items = ["Shoes", "Clothes", "Hairs", "Slides"]
prices = [7000, 5000, 20000, 7500]

# Start with an empty cart total 
cart_total = 0
cart_items = items[0], items[1], items[2], items[-1]

# Use assignment operators (+=) to add prices of some items into cart_total
cart_total += prices[0]
cart_total += prices[1]
cart_total += prices[2]
cart_total += prices[3]

# Print the list of items and the total price using an f-string.
print(f"Items: {items}\nTotal Price: \u20A6{cart_total:,.2f}k")
