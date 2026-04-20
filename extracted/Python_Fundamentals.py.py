# Day-1_basics.py — Basic Python Concepts
# Chargebee Python Training

# ============================================================
# 1. Variables & Data Types
# ============================================================
name = "Nidisha"
age = 21
gpa = 3.8
is_student = True

print("=== Variables & Data Types ===")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"GPA: {gpa}")
print(f"Is Student: {is_student}")
print(f"Type of name: {type(name)}")
print(f"Type of age: {type(age)}")

# ============================================================
# 2. Strings
# ============================================================
print("\n=== Strings ===")
sentence = "  Hello, Python World!  "
print(sentence.strip())           # Remove spaces
print(sentence.upper())           # Uppercase
print(sentence.lower())           # Lowercase
print(sentence.replace("Python", "Chargebee"))
print("Python" in sentence)       # Check substring
words = "apple,banana,cherry"
print(words.split(","))           # Split into list

# ============================================================
# 3. Conditional Statements
# ============================================================
print("\n=== Conditionals ===")
marks = 85

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"

print(f"Marks: {marks} → Grade: {grade}")

# ============================================================
# 4. Loops
# ============================================================
print("\n=== For Loop ===")
fruits = ["apple", "banana", "cherry", "mango"]
for i, fruit in enumerate(fruits):
    print(f"  {i+1}. {fruit}")

print("\n=== While Loop ===")
count = 1
while count <= 5:
    print(f"  Count: {count}")
    count += 1

print("\n=== List Comprehension ===")
squares = [x**2 for x in range(1, 6)]
print(f"  Squares: {squares}")

even_numbers = [x for x in range(1, 21) if x % 2 == 0]
print(f"  Even numbers: {even_numbers}")

# ============================================================
# 5. Functions
# ============================================================
print("\n=== Functions ===")

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def calculate_average(marks_list):
    if not marks_list:
        return 0
    return sum(marks_list) / len(marks_list)

def is_even_odd(number):
    return "Even" if number % 2 == 0 else "Odd"

print(greet("Nidisha"))
print(greet("Nidisha", "Good Morning"))

marks_list = [85, 90, 78, 92, 88]
avg = calculate_average(marks_list)
print(f"Average marks: {avg:.2f}")

for n in [4, 7, 12, 15]:
    print(f"  {n} is {is_even_odd(n)}")

# Lambda function
square = lambda x: x ** 2
print(f"Square of 9: {square(9)}")

# ============================================================
# 6. Lists, Tuples, Sets, Dictionaries
# ============================================================
print("\n=== Data Structures ===")

# List
my_list = [10, 20, 30, 40, 50]
my_list.append(60)
my_list.remove(20)
print(f"List: {my_list}")
print(f"Sliced: {my_list[1:4]}")

# Tuple (immutable)
coordinates = (10.5, 20.3)
print(f"Tuple: {coordinates}")

# Set (no duplicates)
my_set = {1, 2, 3, 3, 4, 4, 5}
print(f"Set: {my_set}")

# Dictionary
student = {
    "name": "Nidisha",
    "age": 21,
    "marks": [85, 90, 78],
    "grade": "A"
}
print(f"\nStudent Name: {student['name']}")
print(f"Student Marks: {student['marks']}")
print(f"Average: {calculate_average(student['marks']):.1f}")

student["email"] = "nidisha@example.com"
print(f"Keys: {list(student.keys())}")

# ============================================================
# 7. Exception Handling
# ============================================================
print("\n=== Exception Handling ===")

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError:
        return "Error: Invalid input type!"
    finally:
        print("  Division attempted.")

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "a"))

# ============================================================
# 8. File I/O
# ============================================================
print("\n=== File I/O ===")

# Write to file
with open("student_data.txt", "w") as f:
    f.write("Name: Nidisha\n")
    f.write("Age: 21\n")
    f.write("Grade: A\n")

# Read from file
with open("student_data.txt", "r") as f:
    content = f.read()
    print("File contents:")
    print(content)

# Append to file
with open("student_data.txt", "a") as f:
    f.write("Course: Python Training\n")

print("File updated successfully!")

# ============================================================
# 9. Modules
# ============================================================
print("\n=== Modules ===")
import math
import random
import datetime

print(f"Square root of 144: {math.sqrt(144)}")
print(f"Pi: {math.pi:.4f}")
print(f"Random number (1-100): {random.randint(1, 100)}")
print(f"Today's date: {datetime.date.today()}")
print(f"Current time: {datetime.datetime.now().strftime('%H:%M:%S')}")

print("\n✅ Day 1 Complete!")
