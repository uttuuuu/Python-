"""
Wap to count the number of vowels in the
word 'education'
"""
vowels = "aeiou"
word = "utkarsh"
count = 0

for char in word:
    if char in vowels:
        count += 1

print(f" total number of vowels in {word} = {count}")