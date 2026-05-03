"""
wap to check if a number is a single digit number,
two digit number and so on up to ....5 digit
"""


num = int(input("Enter the number up to 5 digits:"))

if 0<= num <=9:
    print("It is a one digit number")

elif 10<= num <=99:
    print("It is a two digit number")

elif 100<= num <=999:
    print("It is a three digit number")

elif 1000<= num <=9999:
    print("It is a four digit number")

elif 1000<= num <=99999:
    print("It is a five digit number")

else:
    print("It is greater than five digit")