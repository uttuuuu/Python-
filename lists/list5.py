"""
Nested if with list comprehension
add new list from my_fruits and item if the new
fruit exist in basket and also starts with 'a'
"""

basket = ['apple','banana','cherry','guava']
my_fruits = ['apple','kiwi','grapes','banana']

print([fruit for fruit in my_fruits if fruit in basket if fruit.startswith('a')])


