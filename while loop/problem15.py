"""
wap to print multiplication table of any
number using a while loop
"""
n = int(input("enter the number:-"))

i = 1

while i<=10:
    print(f"{n} x {i} = {n*i}")
    i += 1