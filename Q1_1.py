# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 1
# Question No: 1.1

import math

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Number Pyramid")
    print("5. Future Option")
    print("0. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 0:
        print("Program Ended.")
        break

    elif choice == 1:
        n = int(input("Enter a positive number: "))

        if n < 1:
            print("Enter a positive number.")
            continue

        factors = []
        temp = n
        d = 2

        while d * d <= temp:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1

        if temp > 1:
            factors.append(temp)

        print("Prime Factors:", factors)

        if n > 1 and len(factors) == 1:
            print("Prime Number")
        else:
            print("Not a Prime Number")

    elif choice == 2:
        n = int(input("Enter a number: "))
        digits = str(abs(n))

        armstrong = sum(
            int(x) ** len(digits) for x in digits
        )

        print("Armstrong:", armstrong == n)
        print("Palindrome:", str(n) == str(n)[::-1])

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)

        lcm = 0 if a == 0 or b == 0 else abs(a*b)//gcd

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter rows (1-9): "))

        if not 1 <= rows <= 9:
            print("Enter rows between 1 and 9.")
            continue

        for i in range(1, rows + 1):
            for j in range(i):
                print(j + 1, end=" ")
            print()

    elif choice == 5:
        pass
        print("Future option coming soon.")

    else:
        print("Invalid choice!")