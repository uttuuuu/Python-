"""
Accept a number and check if it is palindromic number
(if number and its reverse are equal)
"""
a = int(input("tell your number:-"))
copy = a

rev = 0

while a>0:
    rev = rev * 10 + a % 10
    a = a//10

if copy==rev:
    print("palindromic number",copy)
else:
    print("not a palindromic number")


