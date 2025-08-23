# 5: Simulated USSD Menu Interaction

# You are to design a mock USSD interface for a mobile service.
print("Dear Valued Customer, Welcome to Farfesadee Telecommunications.") 

try:
            while True: 
                ussd_code = input("\nKindly dial *345# to access this service: ") 
                if ussd_code == "*345#": 
                    print("Kindly select from one of the available services: \n===Main Menu===\n1. Check Balance\n2. Buy Airtime\n3. Buy Data\n4. Exit") 

                    user_choice = input("Enter your choice fron the above menu: ")

            # Implementing Control Flow Structure
                available_balance = 5000 
                if user_choice == "1":
                    print(f"Your available balance is: \u20A6{available_balance:,.2f}k")
                elif user_choice == "2": 
                    print(f"\nKindly enter amount you want to purchase.") 
                    amount = int(input("Enter airtime amount: ")) 
                    if amount <= available_balance: 
                        print(f"An airtime of \u20A6{amount:,.2f}k has been purchased. Current available balance is     now \u20A6{available_balance - amount:,.2f}k") 
                    else: 
                        print("Invalid Amount! Please check your available again.") 
                elif user_choice == "3": 
                    print("\n==Available Data Bundles==\nBundles\t\tValidity\tPrice")
                    print("\n500 MB\t\t2 weeks\t\t\u20A6600\n1 GB\t\t3 weeks\t\t\u20A6800\n1.5 GB\t\t3 weeks\t\t\u20A61,500\n5 GB\t\t30 days\t\t\u20A62,000\n10 GB\t\t30 days\t\t\u20A63,800\n15 GB\t\t30 days\t\t\u20A65,000\n50 GB\t\t2 months\t\u20A610,000") 
                    amount = int(input("Enter amount for data purchase: "))
                    if amount <= available_balance: 
                        print(f"You have successfully purchased \u20A6{amount:,.2f}k worth of data. Your remaning balance is \u20A6{available_balance - amount:,.2f}k")
                    else: 
                        print("Invalid Amount. Please check your balance.")
                elif user_choice == "4":
                        print("You have decided to exit this service.")
                elif user_choice == "5": 
                        raise ValueError("You have selected a wrong option.")
                elif ussd_code.isnumeric(): 
                        raise ValueError("Please enter the correct USSD code.")                   
except ValueError as e: 
        print("\nError: ", e) 
finally:
        print("Thank you for using this service") 