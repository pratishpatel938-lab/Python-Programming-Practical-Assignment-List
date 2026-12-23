# Menu-Driven Number Theory & Pattern Suite Data Types, Type Casting, Operators, Loops & Jump Statements
# proble statement
'''Build a multi-option console program using while, for, and if-elif-else that accepts numeric input
(with explicit type casting and validation) to perform: (a) Prime factors & prime check, (b) Armstrong & Palindrome 
verification, (c) GCD/LCM calculation using operators, and (d) A nested-loop numeric pyramid pattern.
Use continue to re-prompt invalid choices, pass as a placeholder for a future option, and break to exit.'''
# Pratish patel (RU-25-11002)
while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Validate menu choice
    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Please enter a positive number.")
            continue

        # Prime check
        count = 0
        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

        if count == 2:
            print(n, "is a Prime Number")
        else:
            print(n, "is not a Prime Number")

        # Prime factors
        print("Prime Factors:", end=" ")
        temp = n
        i = 2

        while i <= temp:
            if temp % i == 0:
                print(i, end=" ")
                temp = temp // i
            else:
                i += 1

        print()

    elif choice == 2:
        n = int(input("Enter a number: "))

        # Armstrong check
        temp = n
        digits = len(str(abs(n)))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if n >= 0 and total == n:
            print(n, "is an Armstrong Number")
        else:
            print(n, "is not an Armstrong Number")

        # Palindrome check
        temp = n
        reverse = 0

        while temp > 0:
            digit = temp % 10
            reverse = reverse * 10 + digit
            temp //= 10

        if n >= 0 and reverse == n:
            print(n, "is a Palindrome")
        else:
            print(n, "is not a Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if a == 0 or b == 0:
            print("Enter non-zero numbers.")
            continue

        # GCD using Euclidean algorithm
        x, y = abs(a), abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        # LCM calculation
        lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
            continue

        # Numeric pyramid
        for i in range(1, rows + 1):
            for j in range(1, rows - i + 1):
                print(" ", end="")

            for j in range(1, i + 1):
                print(j, end=" ")

            print()

    elif choice == 5:
        pass  # Placeholder for future option
        print("This option will be added in the future.")

    elif choice == 6:
        print("Exiting the program. Thank you!")
        break

    else:
        print("Invalid choice! Please select 1 to 6.")
        continue
