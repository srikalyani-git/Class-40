def add(a, b):
    print("The sum is:", a + b)
    return a + b

def minus(a, b):
    print("The difference is:", a - b)
    return a - b

def multiply(a,b):
    print("The product is:", a * b)
    return a * b

def divide(a,b):
    print("The quotient is:", a / b)
    return a / b

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")
if operation == '+':
    add(num1, num2)
elif operation == '-':
    minus(num1, num2)
elif operation == '*':
    multiply(num1, num2)
elif operation == '/':
    divide(num1, num2)
