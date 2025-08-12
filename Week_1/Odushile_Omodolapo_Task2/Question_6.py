# 6- Electricity Bill formatter
print("\n6. Electricity Bill Formatter\n")
customer_name = input("What is your full name?: ")
units_consumed = int(input("How many units of electricity did you consume in (KWh)?: "))
cost_per_unit = float(input("What is your cost of electricity per unit (#)?: " ))

# Calculate total bill
total_bill = units_consumed * cost_per_unit

#Print formatted receipt
print("\n\t  Electricity Bill Receipt   ")
print(f"\nCustomer Name:\t{customer_name}")
print(f"\nUnits Consumed:\t{units_consumed} KWh")
print(f"\nCost per Unit:\t#{cost_per_unit:,.2f}k")
print(f"\nTotal Bill:\t#{total_bill:,.2f}k")
print("\nThank You for using our service!")