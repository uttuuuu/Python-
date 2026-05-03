# Calculator using match case

num1 = int(input("enter the number1:-"))
num2 = int(input("enter the number2:-"))

operator = input("Enter operator:-")

match operator:
    case "+":
        print("sum is:",num1 + num2)
    case "-":
        print("difference is:",num1 - num2)
    case "*":
        print("multiplication is: ",num1 * num2)
    case "/":
        print("division is: ",num1 / num2)
    case _ :
        print("enter a valid operator")
