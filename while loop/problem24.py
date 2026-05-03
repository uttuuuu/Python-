
"""
wap to find product of digits of a given
number.
"""
i = int(input('enter the number to find product of digits:-'))
prod = 1

while i>0:
    prod = prod * (i%10)
    i = i//10

print("product of digits of number=",prod)


