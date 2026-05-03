"""
Accept a number and check if it is a perfect number or
not. A number whose sum of factors is equal to the
number itself
eg- 6= 1,2,3 =6
"""
n = int(input("Enter the number :-"))
sum = 0
for i in range(1,n):
    if n%i == 0:
        sum = sum+i

if sum == n:
    print("your number is perfect")
else:
    print("your number is not a perfect number")
