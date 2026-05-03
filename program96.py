#find the sum of 'three digit' number entered by the user

number = int(input("enter the number:-"))
a = number%10
number =  number//10
b = number%10
number = number//10
c = number%10
print(a+b+c)


