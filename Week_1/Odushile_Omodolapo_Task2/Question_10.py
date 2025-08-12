# 10- School Fees Breakdown
print("\n10. School Fees Breakdown.\n")
school_name = input("What is the name of your school?: ")
tuition_fee = float(input("How much do you pay as tuition fee?: "))
hostel_fee = float(input("What is the cost of your hostel fee?: "))
feeding_fee = float(input("How much does your school charge as feeding fee?: "))

# Calculate the Total Fee
total_fee = tuition_fee + hostel_fee + feeding_fee

# Print Formatted Receipt
print(f"\n\t School Fees Breakdown")
print(f"\nTuition Fee:\t#{tuition_fee:,.2f}k")
print(f"\nHostel Fee:\t#{hostel_fee:,.2f}k")
print(f"\nFeeding Fee:\t#{feeding_fee:,.2f}k")
print(f"\nTotal Fee:\t#{total_fee:,.2f}k")
