# Write a program to calculate area calculator

print("****AREA CALCULATOR****")
print("""press 1 to get the area of square
         press 2 to get the area of rectangle
         press 3 to get the area of circle 
         press 4 to get the area of triangle""")

choice=int(input("enter the number between 1-4:"))

if choice == 1:
    side = eval(input("enter the length of the square:"))
    area = side*side
    print("area of the square is",area)

elif choice == 2:
    length = eval(input("enter the length of rectangle:"))
    width = eval(input("enter the width of the rectangle:"))
    area = length*width
    print("area of the rectangle is",area)

elif choice == 3:
    radius = eval(input("enter the radius of the circle:"))
    area = ((22/7)*(radius**2))
    print("area of the circle is:",area)

elif choice == 4:
    base = eval(input("enter the base of the triangle:"))
    height = eval(input("enter the height of the triangle:"))
    area = 0.5*base*height
    print("enter the area of the triangle",area)

else:
    print("Invalid operation")



