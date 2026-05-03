"""

Extract username from a given email:
eg- utkarshanand9988@gmail.com
then the username should be utkarshanand9988

"""
s = input("Enter the string:-")

pos = s.index('@')
print(s[0:pos])