"""
wap to find the sum of square of a digits
of a given numbers
"""
i = int(input("enter the number to find sum of square:-"))
sum = 0

while i>0:
    sum = sum + (i%10)*(i%10)
    i = i//10

print("sum of square of digit=",sum)
