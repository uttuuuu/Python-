"""
print all the factors of the number
"""
n = int(input("Which number factors do you want:-"))
for i in range(1,n+1):
    if n%i == 0:
        print(i)