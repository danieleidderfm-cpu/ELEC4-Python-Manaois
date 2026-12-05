
# Name: Daniel Eidderf P. Manaois
# Section: IV-BSIT-A
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026


# Base case: n is 0 or 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)


# Base case: n is 0 or 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n is 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base case: the list is empty or the target is found.
# Recursive call: search(items[1:], target).
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Validate integer input.
def input_number(message, minimum, maximum):
    while True:
        try:
            number = int(input(message))

            if minimum <= number <= maximum:
                return number

            print(
                f"Error: Enter a number from "
                f"{minimum} to {maximum}."
            )

        except ValueError:
            print("Error: Please enter a valid integer.")


# Run the factorial function.
def run_factorial():
    print("\n=== FACTORIAL ===")

    number = input_number("Enter a number: ", 0, 100)

    result = factorial(number)

    print(f"Factorial of {number}: {result}")


# Run the Fibonacci function.
def run_fibonacci():
    print("\n=== FIBONACCI SEQUENCE ===")

    number = input_number(
        "Enter number of terms: ", 1, 25
    )

    sequence = []

    # The loop is outside the recursive function.
    for index in range(number):
        sequence.append(fibonacci(index))

    print(
        "Fibonacci sequence:",
        ", ".join(map(str, sequence))
    )

    print(f"Term number {number}: {sequence[-1]}")


# Run the recursive summation function.
def run_sum():
    print("\n=== SUM OF NUMBERS ===")

    number = input_number("Enter a number: ", 0, 500)

    result = sum_numbers(number)

    print(f"Sum from 1 to {number}: {result}")


# Run the recursive search function.
def run_search():
    print("\n=== RECURSIVE SEARCH ===")

    while True:
        try:
            values = input(
                "Enter numbers separated by spaces: "
            )

            items = list(map(int, values.split()))

            if not items:
                print("Error: Enter at least one number.")
                continue

            if len(items) > 500:
                print("Error: Enter up to 500 numbers.")
                continue

            target = int(input("Enter target number: "))

            result = search(items, target)

            print(f"List: {items}")
            print(f"Target: {target}")
            print(f"Search result: {result}")

            if result:
                print("Target found in the list.")
            else:
                print("Target not found in the list.")

            break

        except ValueError:
            print("Error: Please enter valid integers.")


# Main menu.
def main():
    print("=" * 45)
    print("           RECURSION TOOLKIT")
    print("=" * 45)
    print("Name: Daniel Eidderf P. Manaois")
    print("Section: IV-BSIT-A")
    print("Activity: P6 - Recursion Toolkit")
    print("=" * 45)

    while True:
        print("\n=== MAIN MENU ===")
        print("1. Factorial")
        print("2. Fibonacci Sequence")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            run_factorial()

        elif choice == "2":
            run_fibonacci()

        elif choice == "3":
            run_sum()

        elif choice == "4":
            run_search()

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
