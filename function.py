# Python Functions

def greet(name):
    print("Hello", name)
    print("Welcome to Python Programming!")

def add(a, b):
    return a + b

name = input("Enter your name: ")

greet(name)

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = add(num1, num2)

print("Addition:", result)
