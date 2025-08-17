a = float(input("enter first number: "))
b = float(input("enter second number: "))
operator = input("enter operator (+, -, *, /,^): ")

match operator:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "^":
        print(a ** b)   
    case "/":
        if b != 0:
            print(a / b)
        else:
            print("Division by zero is not allowed.")
    case _:
        print("Invalid operator.")