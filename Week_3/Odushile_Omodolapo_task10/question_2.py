# 2: Word Analyzer

# - Ask the user to input a word.
# - Check if it is all uppercase, all lowercase, or title case.
# - Print the length of the word.

answer = "abeokuta"

try: 
    while True: 
        capital = input("Enter the capital of Ogun state: ")
        if capital.lower() == answer: 
            print("\nCorrect!!!") 
        elif capital.upper() == answer: 
            print("\nCorrect!!!") 
        elif capital.title() == answer: 
            print("\nCorrect!!!") 
            break
        elif capital.isnumeric():
            raise ValueError('Enter words not numbers') 
        elif len(capital) == 0:
            raise ValueError('No answer is not allowed')
except ValueError as e:
    print('Error:', e)