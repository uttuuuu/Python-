"""
Take a number as input and print its table
"""
n = int(input("Enter your number:-"))
for i in range(1,11):
    print(n,"x",i,"=",n*i)

print()

a = int(input("Which table do you want :-"))
for i in range(1,11):
    print(f"{n} * {i} = {n*i}")