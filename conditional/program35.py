#accept name and age from the user and check if the user
# is valid voter or not

name= input("Please tell your name:")
age= int(input("now tell your age:"))
if age>=18:
    print(f"hello {name} you are a valid voter")
else:
    year_left = 18 - age
    print(f"hello {name} you are not a valid voter")
    print(f"you will be eligible to vote after {year_left} year")
