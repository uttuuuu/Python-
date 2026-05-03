"""
wap to count number of consonants in the world 'learning'
"""
word = input("enter the word to check:-")
vowels = "aeiou"
count = 0
index = 0

while index < len(word):
    if word[index].lower() not in vowels and word [index].isalpha():
        count += 1
    index += 1
print(f"number of consonants",count)


