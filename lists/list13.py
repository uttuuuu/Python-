"""
### `Problem 10:` Add Space between Potential Words.

**Example:**

Input:

```bash
['campusxIs', 'bestFor', 'dataScientist']
```

Output:
```bash
['campusx Is', 'best For', 'data Scientist']
```
"""
list = ['campusxIs','bestFor','dataScientist']

result = []

for word in list:
    new_word = ""
    for char in word:
        if char.isupper():
            new_word = new_word + " " + char
        else:
            new_word = new_word + char
    result.append(new_word)

print(result)


