
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 2
# Question No: 2.3

import math

history = []

class NegativeSqrtError(Exception):
    pass

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def power(a, b):
    return math.pow(a, b)


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot find square root of a negative number")
    return math.sqrt(a)


def logarithm(a):
    if a <= 0:
        raise ValueError("Logarithm is defined only for positive numbers")
    return math.log(a)


def sine(a):
    return math.sin(math.radians(a))


def cosine(a):
    return math.cos(math.radians(a))


def tangent(a):
    return math.tan(math.radians(a))

while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Calculation History")
    print("12. Exit")

    choice = input("Enter your choice: ")

    if choice == "12":
        print("Calculator Closed.")
        break

    if choice == "11":
        print("\n----- Calculation History -----")

        if len(history) == 0:
            print("No valid calculations found.")
        else:
            for item in history:
                print(item)

        continue

    status = "FAILED"

    try:

        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = add(a, b)
                operation = "Addition"

            elif choice == "2":
                result = subtract(a, b)
                operation = "Subtraction"

            elif choice == "3":
                result = multiply(a, b)
                operation = "Multiplication"

            elif choice == "4":
                result = divide(a, b)
                operation = "Division"

            else:
                result = power(a, b)
                operation = "Power"

        elif choice in ["6", "7", "8", "9", "10"]:
            a = float(input("Enter a number: "))

            if choice == "6":
                result = square_root(a)
                operation = "Square Root"

            elif choice == "7":
                result = logarithm(a)
                operation = "Logarithm"

            elif choice == "8":
                result = sine(a)
                operation = "Sine"

            elif choice == "9":
                result = cosine(a)
                operation = "Cosine"

            else:
                result = tangent(a)
                operation = "Tangent"

        else:
            raise ValueError("Invalid menu choice")

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError as e:
        print("Division Error:", e)

    except OverflowError:
        print("Overflow Error: Number is too large")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    else:
        print(operation, "Result:", result)

        history.append((operation, a, result))
        status = "SUCCESS"

    finally:
        print("Audit Status:", status)
        print("Calculation Attempt Completed.")


print("\nTotal Valid Calculations:", len(history))
print("Final Calculation History:", history)
print("Calculator Program Ended.")
