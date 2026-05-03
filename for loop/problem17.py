
lower = int(input("enter the number:-"))
upper = int(input("enter the number:-"))

for i in range(lower,upper+1):
    for j in range(2,i):
        if i%j == 0:
            break
    else:
        print(i)

        