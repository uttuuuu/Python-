"""
accept a year and check if it is a leap year or not
"""
year=int(input("tell your year:"))

if (year % 100==0)and (year % 400==0):
    print("year is leap year")

elif (year % 100!=0)and (year % 4==0):
    print("year is leap year")

else:
    print("That's a normal year")


