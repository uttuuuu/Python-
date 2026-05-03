# Nested if else conditional statement

"""
positive negative and zero .positive - even or odd
"""

number = int(input("Enter the number:"))
if number > 0:
    if number % 2==0:
        print("This number is even positive")
    else:
        print("This number is odd positive")

else:
    if number ==0:
        print("The number is zero")
    else:
        print("This number is negative number")