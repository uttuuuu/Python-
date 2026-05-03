
"""
wap to print factorial of a given number
"""
i = int(input("Enter the number:-"))
fact = 1

while (i>0):
    fact = fact*i
    i -= 1

print("Factorial=",fact)