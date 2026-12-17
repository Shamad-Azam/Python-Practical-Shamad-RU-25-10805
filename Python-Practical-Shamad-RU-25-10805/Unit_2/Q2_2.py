
# Name: Md Abdush Shamad Azam
# Roll No: RU-25-10805
# Unit: 2
# Question No: 2.2

operations = 0


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])


def binary_search(numbers, target):
    if len(numbers) == 0:
        return -1

    mid = len(numbers) // 2

    if numbers[mid] == target:
        return mid
    elif target < numbers[mid]:
        return binary_search(numbers[:mid], target)
    else:
        result = binary_search(numbers[mid + 1:], target)

        if result == -1:
            return -1

        return mid + 1 + result


def greet(name="Student"):
    print("Hello", name)


def calculate(a, b=10):
    return a + b


def track_operation():
    global operations
    operations += 1


def show_scope():
    message = "This is a local variable"
    print(message)


def data_pipeline(numbers):
    clean_numbers = list(filter(lambda x: x >= 0, numbers))

    even_numbers = list(filter(lambda x: x % 2 == 0, clean_numbers))

    discounted_values = list(map(lambda x: x * 0.9, even_numbers))

    squared_values = list(map(lambda x: x ** 2, even_numbers))

    print("\nOriginal List:", numbers)
    print("After Removing Negative Numbers:", clean_numbers)
    print("Even Numbers:", even_numbers)
    print("Values After 10% Discount:", discounted_values)
    print("Squared Values:", squared_values)


while True:

    print("\n===== FUNCTIONAL DATA PIPELINE =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        result = [fibonacci(i) for i in range(n)]
        print("Fibonacci Sequence:", result)
        track_operation()

    elif choice == "2":
        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        print("Factorial:", factorial(n))
        track_operation()

    elif choice == "3":
        numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

        print("List Sum:", list_sum(numbers))
        track_operation()

    elif choice == "4":
        numbers = list(map(int, input("Enter sorted numbers separated by spaces: ").split()))
        numbers.sort()

        target = int(input("Enter number to search: "))

        result = binary_search(numbers, target)

        if result == -1:
            print("Number not found.")
        else:
            print("Number found at index:", result)

        track_operation()

    elif choice == "5":
        name = input("Enter your name: ")

        greet()
        greet(name)

        print("Default Argument Result:", calculate(20))
        print("Keyword Argument Result:", calculate(a=20, b=30))

        track_operation()

    elif choice == "6":
        show_scope()

        print("Global Operations Count:", operations)

        track_operation()

        print("Updated Global Operations Count:", operations)

    elif choice == "7":
        numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

        data_pipeline(numbers)
        track_operation()

    elif choice == "8":
        print("Total Operations Executed:", operations)
        print("Program Exited Successfully.")
        break

    else:
        print("Invalid choice. Please try again.")
        continue
