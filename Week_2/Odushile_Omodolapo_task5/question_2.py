# Task 2: Tuple and Input
print("Write 5 names of your friends.") # Ask the user for 5 best friend's names.
friend_1 = input("1. ")
friend_2 = input("2. ")
friend_3 = input("3. ")
friend_4 = input("4. ")
friend_5 = input("5. ")

friends = (friend_1, friend_2, friend_3, friend_4, friend_5 ) #Store them in a tuple friends
print(friends[::-1]) #Print the tuple in reverse order
