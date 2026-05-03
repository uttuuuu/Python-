"""
wap to count occurrences of the character "s" in the
strig 'success'
"""

string = input("enter the string :-")
char_to_count = input("enter the char to count:-")
count = 0
index = 0

while index < len(string):
    if string[index] == char_to_count:
        count += 1
    index += 1

print(f"{char_to_count} = {count}")

