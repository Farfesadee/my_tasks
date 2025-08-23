# 1: Check if a given string starts with "https://"

# Using the "if-else"  and "while True" statements.
try:
    url = input("Enter a URL: ")
    if url.startswith("https://"):
        print("\nWelcome!")
    else: 
        raise(ValueError("Please begin with https:// "))

    # # OR
    # url = input("Enter a URL: ")
    # if (url[0:8]) == "https://": 
    #     print("\nWelcome!")
    # else: 
    #     print("\nIncorrect URL")

    # # OR
    # while True: 
    #     url = input("Enter a URL: ")
    #     if url.lower() == "https://": 
    #         print("\nWelcome!")
    #         break 
    #     print("Incorrect URL!!!")
    
except ValueError as e:
    print('Error:',e) 

finally: 
    print("Thank you for visiting our page.")