"""
User Management & Utility System
Author: Balamanikandan SB
"""

from typing import List, Dict, Generator


# -------------------------------
# Task 1: User Info Manager
# -------------------------------
def create_user(name: str, age: int, role: str) -> Dict:
    return {
        "name": name.title(),
        "age": age,
        "role": role.title()
    }


def display_users(users: List[Dict]) -> None:
    print("\n--- User List ---")
    for user in users:
        print(f"{user['name']} | Age: {user['age']} | Role: {user['role']}")


# -------------------------------
# Task 2: Dynamic Calculator
# -------------------------------
def calculate_total(*numbers: float):
    total = sum(numbers)
    avg = total / len(numbers) if numbers else 0
    return total, avg


# -------------------------------
# Task 3: Keyword Config System
# -------------------------------
def system_config(**settings):
    print("\n--- System Config ---")
    for key, value in settings.items():
        print(f"{key}: {value}")


# -------------------------------
# Task 4: Factorial (Recursion)
# -------------------------------
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)


# -------------------------------
# Task 5: Generator
# -------------------------------
def square_generator(n: int) -> Generator:
    for i in range(n):
        yield i * i


# -------------------------------
# Task 6: Exception Handling
# -------------------------------
def safe_division():
    try:
        num = float(input("Enter numerator: "))
        den = float(input("Enter denominator: "))
        result = num / den
        print("Result:", result)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except ValueError:
        print("Error: Invalid input")

    finally:
        print("Program Completed")


# -------------------------------
# Task 7: File Handling
# -------------------------------
def file_operations(users: List[Dict]):
    file_name = "team_data.txt"

    # Write
    with open(file_name, "w") as f:
        for user in users:
            f.write(f"{user['name']},{user['age']},{user['role']}\n")

    print("\nData written to file.")

    # Read
    with open(file_name, "r") as f:
        print("\n--- File Content ---")
        print(f.read())

    print("File closed:", f.closed)


# -------------------------------
# MAIN EXECUTION
# -------------------------------
def main():
    users = [
        create_user("arun kumar", 28, "backend developer"),
        create_user("kavya r", 25, "data analyst"),
        create_user("suresh babu", 32, "database administrator"),
        create_user("meena krishnan", 27, "hr executive"),
        create_user("praveen raj", 30, "system engineer")
    ]

    display_users(users)

    total, avg = calculate_total(10, 20, 30, 40)
    print("\nTotal:", total, "| Average:", avg)

    system_config(mode="production", version="1.0", region="ap-south")

    print("\nFactorial of 5:", factorial(5))

    print("\n--- Generator Output ---")
    gen = square_generator(5)
    print("Generator Type:", type(gen))

    print("Squares:")
    for val in gen:
        print(val)

    # Exception Handling
    safe_division()

    # File Handling
    file_operations(users)


if __name__ == "__main__":
    main()