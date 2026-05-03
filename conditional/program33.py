marks=int(input("Enter your marks:"))

if 100 >= marks >= 90:
    Grade="Ex"
elif 90 > marks >= 80:
    Grade="A"
elif 80 > marks >= 70:
    Grade="B"
elif 70> marks >= 60:
    Grade="C"
elif 60> marks >= 50:
    Grade="D"
elif marks < 50:
    Grade="Fail"
print("your Grade is:",Grade)
