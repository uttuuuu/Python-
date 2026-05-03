
"""
wap to find the sum of cubes of digits
of a given numbers
"""
i = int(input("enter the number to find the sum of cubes:-"))
sum = 0

while i>0:
    sum = sum +(i%10)*(i%10)*(i%10)
    i = i//10

print("sum of cubes of digits=",sum)