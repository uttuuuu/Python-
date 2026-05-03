eng_marks=int(input("Enter your marks in english:"))
math_marks=int(input("Enter your marks in math:"))

if eng_marks>=80 and math_marks>=80:
    print("Grade A")
elif eng_marks>=80 or math_marks>=80:
    print("Grade B")
else:
    print("Grade C")
