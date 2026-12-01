"""
    41. Write a program to demonstrate different types 
    of errors and exceptions in Python.
"""
# Syntax error example (commented)
# print("Hello"

# Runtime error
try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# Value error
try:
    num = int("hello")
except ValueError:
    print("Invalid Value")

# Name error
try:
    print(x)
except NameError:
    print("Variable is not defined")
