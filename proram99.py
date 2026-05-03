"""
wap to do all operation in stack data structure
"""
l=[]
while True:
    c=int(input("""
    
    1 Push element
    2 Pop element
    3 Peek element
    4 Display element
    5 Exit
    
    """))
    if c==1:
        n=input("enter the value:-")
        l.append(n)
        print(l)

    elif c==2:
        if len(l)==0:
            print("empty stack")
        else:
            p=l.pop()
            print(p)
            print(l)
    elif c==3:
        if len(l)==0:
            print("empty stack")
        else:
            print("last stack value:-",[-1])
    elif c==4:
        print("Display stack",l)
    elif c==5:
        break;
    else:
        print("Invalid opr....")


