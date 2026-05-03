"""
Login authentication using conditional statement.
Assume you hava a predefined username and password .
Wap that promotes the user to enter a username
both username and password are correct
username is correct and password is incorrect
username is incorrect
"""

predefined_username = "Utkarsh"
predefined_password = "Satyarthi@12345"

username = input("enter your username:")
password = input("enter your password:")

if username == predefined_username:
    if password == predefined_password:
        print("welcome! login was successful")
    else:
        print("Incorrect password")


else:
    print("Invalid username")