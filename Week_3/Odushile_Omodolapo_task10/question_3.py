# 3: Create a Unique Voters Registration System

# Ask for voter names and store in a set.
try: 
        print("\nList of Eligibile Voters.")
        voter_1 = input("Enter your name: ")
        voter_2 = input("Enter your name: ")
        voter_3 = input("Enter your name: ")
        voter_4 = input("Enter your name: ")
        voter_5 = input("Enter your name: ")

        # Store voters names in a set.
        voters = set()

        # If a voter tries to register twice, display a warning.
        for voter in [voter_1, voter_2, voter_3, voter_4, voter_5]: 
            if voter in voters: 
                raise ValueError("An existing voter tried to register more than once.")
            elif voter.isnumeric():
                raise ValueError("You cannot enter your name in digits.")
            elif len(voter) == 0:
                raise ValueError("You can't leave space blank.")
            else:
                voters.add(voter) 
except ValueError as e: 
        print("\nError: ", e)

  # After registration, display the total number of unique voters.
print("\nTotal number of unique voters: ", len(voters))
print("Voters list:", ", " .join(voters))