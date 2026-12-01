"""
    43. Write a program to define and raise user
    defined exceptions.
"""
class AgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise AgeError("You are not eligible")

    else:
        print("You are eligible")

except AgeError as e:
    print(e)
