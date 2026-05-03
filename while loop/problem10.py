"""
wap to calculate 3 to the power of 4
"""
base = int(input("enter the number:-"))
exponent = int(input("enter the power:-"))

result = 1
counter = 0

while counter <= exponent:
    result *= base
    counter += 1
print(base,"to the power of ",result)
