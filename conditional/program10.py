# from pyexpat.errors import messages

p1= "make a lot of money"
p2= "buy now"
p3= "subscribe this"
p4= "click this"

messages= input("enter your comment:")

if p1 in messages or p2 in messages or p3 in messages or p4 in messages:
    print("This comment is a spam")
else:
    print("This comment is not a spam")

