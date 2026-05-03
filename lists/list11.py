"""
`Problem 8:` Split String of list on K character.

**Example :**

Input:
```bash
['CampusX is a channel', 'for data-science', 'aspirants.']
```

Output:
```bash
['CampusX', 'is', 'a', 'channel', 'for', 'data-science', 'aspirants.']
```
"""
list1 = ['CampusX', 'is', 'a', 'channel', 'for', 'data-science', 'aspirants.']

result = []

for sentence in list1:
    words = sentence.split()

    for word in words:
        result.append(word)

print(result)
