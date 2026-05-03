"""
wap to check if a given number such as 16 is a perfect square
"""

num = int(input("enter the number to check:-"))
i = 1
is_perfect_square = False

while i * i <= num:
    if i * i == num:
        is_perfect_square = True
    i += 1
    break

if is_perfect_square:
    print(f"{num} is a perfect square")

else:
    print(f"{num} is not a perfect square")
