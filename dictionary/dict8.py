"update():adds a new value or update existing value"

d = {
    'course':'python',
    'fees':8000,
    'duration':'2months'
}

d.update({'mode':'online'})
print(d)

d.update({'fees':10000})
print(d)