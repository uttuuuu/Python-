"""
Check weather a number is prime or not
"""
from itertools import count

n = int(input("check your number is prime or not:-"))

Count = 0
for i in range(1,n+1):
    if n%i == 0:
         Count = Count + 1

if Count == 2:
    print("The number is prime ")
else:
    print("The number is not prime")
