"""
    44.Write a program to demonstrate the use of 
    assert statement.  
"""
num = int(input("Enter your age: "))

try:
    assert num >= 18, "Age must be 18 or above"
    print("You are eligible")

except AssertionError as e:
    print("Error:", e)
