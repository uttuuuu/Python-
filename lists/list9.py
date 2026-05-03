"""
 Running Sum on list
Write a program to print a list after performing
running sum on it.
"""
list1 = [1,2,3,4,5,6]

sum = 0
result = []

for num in list1:

    sum = sum + num
    result.append(sum)

print(result)
