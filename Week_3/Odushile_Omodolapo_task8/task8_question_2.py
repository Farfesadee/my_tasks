# # Task 2:
# # Comment the code below appropriately using docstring , explain what the code is doing.
# name = input("Enter your name: ") # Requesting for user's name
# age = int(input("Enter your age: ")) # Requesting for user's age
# score = int(input("Enter your test score: ")) # Requesting for user's test score

# eligibility = (age < 18) and (score > 70) # Eligibility criteria: age must not be less than 18 while the score score must not be greater than 70.

# print(f"Candidate: {name}\nAge: {age}\nScore: {score}\nEligible: {eligibility}") # Output: The output is strictly dependent on if the the candidate meets the condition of not being less than 18 years and having a score of nothing less than 70.

# Federal Government Scholarship Key Eligibity Requirements:
print("\t===Federal Government Scholarship===")
print("\nEnroll for the ongoing Federal Government Scholarship by supplying either a (Yes or No) to the following info.")

citizenship = input("Are you a citizen of Nigeria?: ").title()
enrollment = input("Are you a registered full-time Undergraduate student in a recognized Nigerian University?: ").title()
other_scholarship = input("Are you a current beneficiary of any scholarship programs from the Oil and Gas industry, whether national or international?: ").title()
academic_qualification = input("Do you have have at least five credits in your O' Level result (Mathematics and English inclusive)?: ").title()

eligibility = (citizenship == "Yes") and (enrollment == "Yes") and (other_scholarship == "No") and (academic_qualification == "Yes")
result = {True: "Congratulations, you are eligible for the scholarship, kindly check your mail for further steps.", False: "Sorry you are not eligible for this scholarship, try again some other time."}

print(f"\nAre you a citizen of Nigeria?: {citizenship}\nFull-time undergraduate?: {enrollment}\nBeneciary of any exisiting scholarship?: {other_scholarship}\nMinimun of 5 credits?: {academic_qualification}\n\n\t===Eligibility Status===\nEligibility Status: {result[eligibility]}")