# Task 7: 
cities = ["Lagos", "Ilorin", "Abeokuta", "Osogbo", "Ibadan"] # Create a list of five cities
print(cities)
new_city = input("Enter a new city to replace the third city on the  above list: ") # Replace the third city with a new one
cities[2] = new_city
cities.pop() #Remove the last city

new_city_start = ("Dutse") # Add a new city to the beginning of the list.

cities.insert(0, new_city_start)

print("Updated list of cities:", cities) # Print the updated list.