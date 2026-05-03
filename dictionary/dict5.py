"items() function : returns th entire items of th dict.."

d = {
    'course': 'python',
    'fees': 8000,
    'duration': '2months'
}

print(d.items())

for key,values in d.items():
    print(key,":",values)
    


