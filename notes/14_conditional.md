## 1. Conditional Statements in Python

Conditional statements allow your program to make decisions based on conditions (True/False). Python uses if, elif, and else.

## Syntax
if condition1:
    # execute if condition1 is True
elif condition2:
    # execute if condition2 is True
else:
    # execute if none of the above conditions are True


## if → checks the first condition.
elif → "else if", checks another condition if previous if was False.
else → executes if all above conditions are False.
Example 1: Basic If-Else
num = 10

if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")


Output:
Positive number


## Example 2: Nested If
num = 25

if num > 0:
    if num % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")
else:
    print("Negative number")


Output:
Positive Odd

## Example 3: One-line If (Ternary Operator)
num = 5
result = "Even" if num % 2 == 0 else "Odd"
print(result)


Output:
Odd

Important Points

Python uses indentation instead of {} to define blocks.
Conditions return True or False.
Python considers the following as False:
0, 0.0, 0j

None

False

Empty sequences/collections: '', (), [], {}, set()
All others are True.


## Logical operators can combine conditions:

and → both must be True
or → at least one True
not → negates

## Example 4: Using Logical Operators
age = 20
citizen = True

if age >= 18 and citizen:
    print("Eligible to vote")
else:
    print("Not eligible")


Output:
Eligible to vote

## Example 5: Membership in Conditional
fruits = ["apple", "banana", "cherry"]

if "banana" in fruits:
    print("Banana is available")
else:
    print("Banana is not available")


Output:
Banana is available
Common Interview Questions
Check if a number is positive, negative, or zero.
Already covered in Example 1.


## Check if a number is odd or even.

num = 7
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


## Find the largest of 3 numbers.

a, b, c = 5, 9, 3
if a >= b and a >= c:
    print("a is largest")
elif b >= a and b >= c:
    print("b is largest")
else:
    print("c is largest")


## Check if a string is empty or not.

s = ""
if s:
    print("Not empty")
else:
    print("Empty")


## Nested condition example: Check grades

marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")



## What is assert?

assert checks if a given condition is True.
If it’s True → nothing happens, the program continues.
If it’s False → Python raises an AssertionError (with an optional error message).

🔹 Syntax
assert condition, "optional_error_message"
🔹 Examples

x = 5
assert x > 0   # condition is True, so no error
assert x < 0   # condition is False → AssertionError


Output:
AssertionError

age = -3
assert age >= 0, "Age cannot be negative!"


Output:
AssertionError: Age cannot be negative!


Inside a function

def divide(a, b):
    assert b != 0, "Denominator cannot be zero"
    return a / b

print(divide(10, 2))  #  5.0
print(divide(10, 0))  #  AssertionError

## 🔹 Why use assert?

It’s mainly for debugging → to catch unexpected conditions early.
Helps ensure assumptions in your program are correct.
⚠️ Important note
assert is meant for debugging, not for user input validation in production code.

If Python is run with the -O (optimize) flag, all assert statements are ignored.

assert is like saying:
➡️ “I expect this condition to always be true. If not, stop the program and show an error.”