
"""
Count the frequency of particular character
in a provided string
eg-'hello how are you',is the string,the
frequency of h in the string is 2
"""
s = input("Enter the string:-")
term = input("what would you like to search:-")

counter = 0
for i in s:
    if i == term:
        counter+=1

print('frequency=',counter)