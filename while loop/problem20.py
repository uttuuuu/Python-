"""
wap to find the sum of digits of a given
numbers
"""
i = int(input("enter numbers to find sum:-"))
sum = 0

while i>0:
    sum = sum+i%10
    i = i//10

print("sum of digits of numbers=",sum)