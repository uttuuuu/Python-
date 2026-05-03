"""
wap to print sum of cubes from 1 to n
"""
n = int(input('enter the number:-'))
i = 1
sum = 0

while i<=n:
    sum = sum+(i**i)
    i += 1
print("Sum =",sum)