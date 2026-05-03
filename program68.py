"""
Count all letters,digit and special symbols from a given
string
Given: str1 = "P@#yn26at^&i5ve"
Expected outcomes:
total counts of chars,digits,and symbols
Char=8
Digits= 3
Symbol = 4
"""
from unicodedata import digit

a = "P@#yn26at^&i5ve"

char = 0
digit = 0
spchr = 0

for i in a:
    if i.isdigit():
        digit +=1
    elif i.isalpha():
        char +=1
    else:
        spchr +=1

print(f"your digit are{digit}\n your alphabet are {char}\n your special char are{spchr}\n")





