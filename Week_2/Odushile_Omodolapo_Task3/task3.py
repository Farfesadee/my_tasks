# Task 1
# 1.Write a program to take a string input from the user and display it in uppercase.
program = "In the beginning was the word, the word was with God and God was the word."
print(program.upper()) 

# 2. Given the string "python", print its first and last characters.
name = "python"
print(name[0])
print(name[-1])

# 3. Ask the user the user for their name and print "Hello," where is the user's input.
user_name = input("What is your name?: ")
print("Hello,! where is the user's input?.")
print(f"It is here, {user_name}")

# 4. Write a program to count the number of characters in a string without using len().
program = "In the beginning was the word, the word was with God and God was the word."
print(program.find("d"))
print(program.rfind("i"))

# 5. Given "Hello World", replace "World" with "Python"
message = "Hello World"
print(message.replace("World", "Python"))

# Task 2
# 6. Check if a given string contains the substring "python" (case-insensitive).
text = "I love learning Python"
print("Python" in text)

# 7. Write a program to reverse a string without using slicing ([::-1]).
word = "beautiful"
reversed_word = " ".join(reversed(word))
print(reversed_word)

# 8. Given a string with extra spaces, remove the leading and trailing spaces.
word = "     I love learning python"
print(word.strip())

# 9. Ask the user to enter a sentence and print the number of vowels in it.
question = input("Write any random sentence that comes to your mind: ")
sentence = question.lower()
print("You have", sentence.count("a") + sentence.count("e") + sentence.count("i") + sentence.count("o") + sentence.count("u"), "vowels in the sentence.")

# 10. Convert a string "1234" to an integer and multiply it by 2.
char = "1234"
print(int(char) * 2)

# Task 3: Pattern Matching & Splitting

# 11. Given "apple,banana,orange", split the string into a list of fruits.
fruits = "apple,banana,orange"
print(fruits.splitlines())

# 12. Ask the user for a sentence and print each word on a new line.
question = input("Write any random sentence: ")
print(question.splitlines())

# 13. Replace all spaces in a string with underscore(_)
replace_name = "I love learning python"
print(replace_name.replace(" ", "_"))

# 14. Count how many times the letter "a" appears in "Banana"
fruit = "Banana"
print(fruit.count("a"))

# 15. Check if a given string starts with "https://"
website = "https://.remote.com"
print(website.startswith("https://"))