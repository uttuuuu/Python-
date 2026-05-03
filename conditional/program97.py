email = input("Enter your email: ")
password = input("Enter your password: ")

if email == "utkarshanand9988@gmail.com" and password == "1234":
    print("welcome")
elif email == "utkarshanand9988@gmail.com" and password != "1234":
    print("incorrect password")
    password = input("Enter your password again: ")
    if password == "1234":
        print("welcome")
    else:
        print("try again")
else:
    print("incorrect password")
