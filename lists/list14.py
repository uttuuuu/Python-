"""
### `Problem 11:` Write a program that can perform union operation on 2 lists

**Example:**

Input:

```bash
[1,2,3,4,5,1]
[2,3,5,7,8]
```

Output:
```bash
[1,2,3,4,5,7,8]
```
"""
list1 = [1,2,3,4,5,1]
list2 = [2,3,5,7,8]

result = []

for i in list1:
    if i not in result:
        result.append(i)

for i in list2:
    if i not in result:
        result.append(i)

print(result)