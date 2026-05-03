"""
Check string is palindrome or not(it means the opposite
of a name is same)
"""
a = "NAMAN"

b = ""

for i in range(len(a)-1,-1,-1):
    b = b+a[i]

if b == a:
    print("Your string is palindrome")
else:
    print("your string is not palindrome")
