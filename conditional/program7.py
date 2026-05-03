a=int(input("enter your age:"))

# if statement no 1
if a%2==0:
    print("a is even number")
#end of statement number 1

# if statement number 2
if a>=18:
    print("you are above the age of consent")
    print("good for you")

elif a<0:
    print("you are entering a invalid age")
else:
    print("you are below the age of consent")

# end of statement number 2
print("end of program")
