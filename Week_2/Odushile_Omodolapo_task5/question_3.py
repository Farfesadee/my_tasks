# Task 3: Tuple Operations
print("Make a list of any 5 states in Nigeria.") 
state_1 = input("1. ")
state_2 = input("2. ")
state_3 = input("3. ")
state_4 = input("4. ")
state_5 = input("5. ")

states = (state_1, state_2, state_3, state_4, state_5) #  Create a tuple of 5 Nigerian states entered by the user

print(states[0]) # Print the first and last state
print(states[4])

print("Lagos" in states) # Check if "Lagos" is in the tuple.
print(len(states)) # Print the number of states entered.
print(type(states))
