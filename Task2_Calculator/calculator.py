# Calculator
# CodSoft Python Programming Internship - Task 2

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b

def modulus(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a % b

def power(a, b):
    return a ** b

def floor_division(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a // b


while True:

    print("\n" + "=" * 45)
    print("           CALCULATOR")
    print("=" * 45)

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Floor Division")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice == "8":
        print("\nThank you for using Calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid Choice!")
        continue

    try:
        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))
    except ValueError:
        print("Please enter valid numbers.")
        continue

    if choice == "1":
        result = add(num1, num2)

    elif choice == "2":
        result = subtract(num1, num2)

    elif choice == "3":
        result = multiply(num1, num2)

    elif choice == "4":
        result = divide(num1, num2)

    elif choice == "5":
        result = modulus(num1, num2)

    elif choice == "6":
        result = power(num1, num2)

    elif choice == "7":
        result = floor_division(num1, num2)

    print(f"\nResult = {result}")