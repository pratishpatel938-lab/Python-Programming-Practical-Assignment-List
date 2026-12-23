# Functional Data Pipeline & Recursive Toolkit Functions, Scope, Lambda, Map/Filter & Recursion

# Pratish patel (RU-25-11002)
# Global variable
total_operations = 0


# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# Recursive List Sum
def list_sum(arr, n):
    if n == 0:
        return 0
    return arr[n-1] + list_sum(arr, n-1)


# Recursive Binary Search
def binary_search(arr, low, high, key):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, low, mid-1, key)

    else:
        return binary_search(arr, mid+1, high, key)


# Default argument
def greet(name="Student"):
    print("Hello", name)


# Keyword arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)


# Local and Global Scope
def operation():
    global total_operations
    total_operations += 1
    print("Operation executed!")


# Main Menu
while True:

    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

        operation()

    elif choice == 2:

        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        print("Factorial:", factorial(n))
        operation()

    elif choice == 3:

        arr = list(map(int, input("Enter list elements: ").split()))

        print("List Sum:", list_sum(arr, len(arr)))
        operation()

    elif choice == 4:

        arr = list(map(int, input("Enter sorted list: ").split()))

        key = int(input("Enter element to search: "))

        result = binary_search(arr, 0, len(arr)-1, key)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at index:", result)

        operation()

    elif choice == 5:

        name = input("Enter name (press Enter for default): ")

        if name == "":
            greet()
        else:
            greet(name)

        student(age=20, name="Rahul")

        operation()

    elif choice == 6:

        print("Global Operations Before:", total_operations)

        operation()

        print("Global Operations After:", total_operations)

        local_variable = 100
        print("Local Variable:", local_variable)

    elif choice == 7:

        arr = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        clean = list(filter(lambda x: x >= 0, arr))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, clean))

        # Square numbers
        squared = list(map(lambda x: x ** 2, even))

        # Apply 10% discount
        discounted = list(map(lambda x: x * 0.90, even))

        print("Original List:", arr)
        print("Clean List:", clean)
        print("Even Numbers:", even)
        print("Squared Values:", squared)
        print("Discounted Values:", discounted)

        operation()

    elif choice == 8:

        print("Total Operations Executed:", total_operations)
        print("Program Exited!")
        break

    else:
        print("Invalid Choice!")
