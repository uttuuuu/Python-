"Nested dictionary:dictionary inside dictionary"

course={
    'php':{'duration':'3 months','fees':15000},
    'python':{'duration':'2 months','fees':10000},
    'java':{'duration':'2 months','fees':12000},
}

print(course)
course['java']['fees']=5000
print(course['php']['fees'])

for k,v in course.items():
    print(k,":",v)
    print(k,v['duration'],v['fees'])
