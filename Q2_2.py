
# Name: Shraddha Dewangan
# Roll No: 11387
# Unit: 2
# Question No: 2.2

operation_count = 0


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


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
        return -1 if result == -1 else mid + 1 + result


def calculate(a, b=0):
    global operation_count
    operation_count += 1
    return a + b


def data_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    even = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: x * 0.90, even))
    squared = list(map(lambda x: x ** 2, even))

    print("Original List:", numbers)
    print("Cleaned List:", clean)
    print("Even Numbers:", even)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


def main():
    global operation_count

    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Fibonacci")
        print("2. Factorial")
        print("3. Recursive List Sum")
        print("4. Binary Search")
        print("5. Default and Keyword Arguments")
        print("6. Data Transformation Pipeline")
        print("0. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 0:
                print("Program Ended.")
                break

            elif choice == 1:
                n = int(input("Enter number (0-30): "))
                if not 0 <= n <= 30:
                    print("Enter a number from 0 to 30.")
                    continue
                print("Fibonacci:", fibonacci(n))

            elif choice == 2:
                n = int(input("Enter number (0-30): "))
                if not 0 <= n <= 30:
                    print("Enter a number from 0 to 30.")
                    continue
                print("Factorial:", factorial(n))

            elif choice == 3:
                numbers = list(map(int, input(
                    "Enter numbers separated by spaces: "
                ).split()))
                print("Recursive Sum:", recursive_sum(numbers))

            elif choice == 4:
                numbers = sorted(list(map(int, input(
                    "Enter numbers separated by spaces: "
                ).split())))
                target = int(input("Enter target number: "))
                print("Sorted List:", numbers)
                print("Index:", binary_search(numbers, target))

            elif choice == 5:
                print("Default Argument:", calculate(10))
                print("Keyword Argument:", calculate(a=5, b=7))
                local_value = "Local variable inside main"
                print(local_value)
                print("Global Operation Count:", operation_count)

            elif choice == 6:
                numbers = list(map(int, input(
                    "Enter numbers separated by spaces: "
                ).split()))
                data_pipeline(numbers)

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter valid numeric input.")


if __name__ == "__main__":
    main()
