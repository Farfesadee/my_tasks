# 9. Ask the user to enter a sentence and print the number of vowels in it.
question = input("Write any random sentence that comes to your mind: ")
sentence = question.lower()
print("You have", sentence.count("a") + sentence.count("e") + sentence.count("i") + sentence.count("o") + sentence.count("u"), "vowels in the sentence.")

