"""
take positive integer input and tell if it is a four
digit number or not
"""
number=int(input("Enter the number:"))

if 1000 <= number <= 9999:
    print("It is a four digit number")

else:
    print("It is not a four digit number ")


