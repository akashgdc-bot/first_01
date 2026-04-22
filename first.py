# Simple Calculator

def add(a, b, c):
    return a + b + c

def subtract(a, b):
    return a - b

def multiply(a, b, c):
    return a * b * c

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Taking input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

print("Choose operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4): ")

if choice == '1':
    print("Result:", add(num1, num2, num3))

elif choice == '2':
    print("Result:", subtract(num1, num2,))

elif choice == '3':
    print("Result:", multiply(num1, num2, num3))

elif choice == '4':
    print("Result:", divide(num1, num2))

else:
    print("Invalid input number")
