"""
wap to calculate the factorial of a given
number ,such as 5
"""

n = 5
factorial = 1

for i in range(1,n+1):
    factorial *= i

print(f"factorial of {n}={factorial}")