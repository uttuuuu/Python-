"""
Write a program which can remove a particular
character from a string
"""

s = input("Enter the string:-")
term = input("what would you like to remove")

result = ''
for i in s:
    if i != term:
        result += i

print(result)