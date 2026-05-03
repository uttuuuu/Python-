"del() and pop() it is a keyword "

d = {
    'course':'python',
    'fees':8000,
    'duration':'2months'
}
# del d['fees']
# print(d)

d.pop('course')
print(d)