
"""
wap to check whether a given number is palindrome
or not
"""
i = int(input("enter the number:-"))
n = i
rev = 0

while(i>0):
    rev = (rev*10)+i%10
    i = i//10

if(n==rev):
    print("Number is palindrome")
else:
    print("Number is not palindrome")