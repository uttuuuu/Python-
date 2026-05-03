# Q3: Admission Eligibility: A university has the following
# eligibility criteria for admission:
# Marks in Mathematics >= 65
# Marks in Physics >= 55
# Marks in Chemistry >= 50
# Total marks in all three subjects >= 180 OR-
# -Total marks in Mathematics and Physics >= 140
# Write a program that takes marks in three subjects as input and prints whether the student is eligible for admission.

math_marks = int(input("Enter the maths_marks"))
physics_marks = int(input("Enter the physics_marks"))
chemistry_marks = int(input("Enter the chemistry_marks"))

if (math_marks >= 65 and
    physics_marks >= 55 and
    chemistry_marks >= 50 and (math_marks+physics_marks+chemistry_marks)>=180 or
    (math_marks+physics_marks) >= 140):
    print("you are valid for admission")

else:
    print("you are not valid for admission")
