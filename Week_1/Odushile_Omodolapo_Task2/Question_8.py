# 8- Transport Fare Calculator
print("\n8. Transport Fare Calculator\n")
distance_covered = float(input("What is the total distance covered in (km)?: "))
fare_per_km = float(input("What is the cost of fare per km?: "))

# Calculate Total fare
total_fare = distance_covered * fare_per_km

# Display Total Fare
print(f"\nThe total fare price is #{total_fare:,.2f}k\n")
