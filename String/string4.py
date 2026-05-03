"""
Iteration in string(reverse example)
"""
a = "utkarsh satyarthi"
t = len(a)
print(t)

for i in range(t-1,-1,-1):
    print(i, "=", a[i])