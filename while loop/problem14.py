"""
wap that print the sum of first n natural number .
for ex- if n=5 , then output should be 1+2+3+4+5=15
"""
n = int(input("enter the number:-"))

num = n
sum = 0

while n >= 1:
    sum += n
    n -= 1

print(f" sum of {num} natural number = {sum}")