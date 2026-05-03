"""
Wap to convert s string to title case without
using the title()
"""
s = input("Enter the string:-")
L = []

for i in s.split():
    L.append(i[0].upper() + i[1:].lower())

print(" ".join(L))