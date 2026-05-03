
"""
wap to check whether a given number is
armstrong or not
"""
i = int(input("enter the number:-"))
n = i
sum = 0

while i>0:
    sum = sum+(i%10)*(i%10)*(i%10)
    i = i//10

if n == sum:
    print("Number is armstrong")

else:
    print("Number is not armstrong")
