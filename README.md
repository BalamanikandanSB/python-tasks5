# Python User Management & Utility System

## 📌 Project Overview

This project is a structured Python-based utility system designed to demonstrate core programming concepts with real-world usage patterns. It combines user management, mathematical operations, system configuration, error handling, and file processing into a single executable script.

The implementation follows clean coding practices, modular design, and efficient memory handling techniques.

---

## 🎯 Objectives

* Demonstrate Python function design and reusability
* Implement dynamic argument handling (*args and **kwargs)
* Apply recursion for problem-solving
* Optimize memory usage using generators
* Handle runtime errors gracefully
* Perform file operations (read/write)
* Simulate real-world user data processing

---

## 🧩 Features

### 1. User Information Manager

* Creates user records using functions
* Stores data using dictionaries and lists
* Formats names properly using `.title()`
* Displays structured user details

---

### 2. Dynamic Calculator

* Accepts unlimited numeric inputs using `*args`
* Calculates total and average
* Handles empty input safely

---

### 3. System Configuration Module

* Accepts flexible configuration using `**kwargs`
* Displays key-value settings dynamically

---

### 4. Factorial Service (Recursion)

* Calculates factorial using recursion
* Handles edge cases:

  * Zero input
  * Negative input (raises error)

---

### 5. Memory Optimization using Generator

* Generates square values using `yield`
* Avoids storing large data in memory
* Demonstrates difference between list and generator

---

### 6. Exception Handling Module

* Handles:

  * Division by zero
  * Invalid user input
* Ensures program completion using `finally`

---

### 7. File Handling System

* Writes user data to `team_data.txt`
* Reads and displays file content
* Verifies file closure

---

## 📂 Project Structure

```
python tasks5/
│── tasks.py
│── team_data.txt
│── README.md
```

---

## ▶️ How to Run the Project

### Step 1: Navigate to project folder

```bash
cd python-user-system
```

### Step 2: Run the script

```bash
python tasks.py
```

---

## 🧪 Sample Execution Flow

1. User data is created and displayed
2. Calculator outputs total and average
3. Configuration settings are printed
4. Factorial value is calculated
5. Generator outputs square numbers
6. User inputs values for division
7. Result is displayed with error handling
8. Data is written and read from file

---

## 📊 Example Output

```
Factorial of 5: 120

Squares:
0 1 4 9 16

Enter numerator: 10
Enter denominator: 2

Result: 5.0
Program Completed

--- File Content ---
Arun Kumar,28,Backend Developer
...
```

---

## ⚙️ Requirements

* Python 3.x
* No external libraries required

---

## 🧠 Concepts Covered

* Functions & Modularity
* Data Structures (List, Dictionary)
* *args and **kwargs
* Recursion
* Generators
* Exception Handling
* File I/O Operations

---

## 🚀 Improvements (Future Scope)

* Add database integration (SQLite/MySQL)
* Convert into CLI tool
* Add logging system
* Implement unit testing
* Build REST API using Flask/FastAPI

---

## 👨‍💻 Author

Balamanikandan SB

---

## 📌 Notes

This project is designed for learning and demonstration purposes, following clean code practices and structured programming approach.
