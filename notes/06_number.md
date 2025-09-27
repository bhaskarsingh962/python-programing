📘 Numbers in Python – Complete Notes
## 🔹 1. What are Numbers in Python?

Python supports multiple numeric types:

int → integers (arbitrary precision)

float → floating-point numbers (64-bit, IEEE 754 double precision)

complex → numbers with real + imaginary part

bool → subclass of int (True == 1, False == 0)

a = 10        # int
b = 3.14      # float
c = 2 + 3j    # complex
d = True      # bool (int subclass)

## 🔹 2. Number Operations & Operators
Arithmetic Operators
x, y = 10, 3

print(x + y)   # 13
print(x - y)   # 7
print(x * y)   # 30
print(x / y)   # 3.333...
print(x // y)  # 3 (floor division)
print(x % y)   # 1 (modulus)
print(x ** y)  # 1000 (power)

Unary Operators
x = -5
print(+x)   # -5
print(-x)   # 5

## 🔹 3. __repr__ vs __str__ vs print

__repr__: Official representation (debugging/developer).

__str__: Readable representation (user-friendly).

print(): Calls __str__ if available, else __repr__.

n = 123
print(repr(n))   # '123'
print(str(n))    # '123'

## 🔹 4. Comparison Operations
x, y = 10, 20

print(x == y)  # False
print(x != y)  # True
print(x < y)   # True
print(x <= y)  # True
print(x > y)   # False
print(x >= y)  # False

## 🔹 5. Chained Comparison
x = 5
print(1 < x < 10)      # True
print(1 < x and x < 10)  # Equivalent

## 🔹 6. Number Systems: Binary, Octal, Hex
Conversion
print(bin(10))   # '0b1010'
print(oct(10))   # '0o12'
print(hex(10))   # '0xa'

Parsing Strings
print(int('64', 8))   # 52 (octal → decimal)
print(int('45', 16))  # 69 (hex → decimal)

## 🔹 7. Bitwise Operators
a, b = 6, 3   # 6 = 110, 3 = 011

print(a & b)   # 2 (AND)
print(a | b)   # 7 (OR)
print(a ^ b)   # 5 (XOR)
print(~a)      # -7 (NOT)
print(a << 1)  # 12 (shift left)
print(a >> 1)  # 3 (shift right)

## 🔹 8. math Library
import math

print(math.sqrt(16))    # 4.0
print(math.factorial(5)) # 120
print(math.gcd(12, 18))  # 6
print(math.ceil(3.2))    # 4
print(math.floor(3.8))   # 3
print(math.pi)           # 3.14159...
print(math.e)            # 2.71828...

## 🔹 9. Complex Numbers
z = 2 + 3j
print(z.real)     # 2.0
print(z.imag)     # 3.0
print(abs(z))     # 3.6055...
print(z.conjugate()) # (2-3j)


cmath module supports advanced operations:

import cmath
print(cmath.phase(1+1j))  # angle in radians

## 🔹 10. Random Numbers
import random

print(random.random())        # 0 <= x < 1
print(random.randint(1, 10))  # int [1,10]
print(random.choice([1, 2, 3, 4]))  # random element
print(random.shuffle([1,2,3,4]))    # shuffle list
print(random.uniform(1, 5))   # float in range

## 🔹 11. Floating-Point Precision Problem
print((0.1+0.1+0.1) - 0.3)  # 5.551115123125783e-17


Reason: Floating-point numbers are stored in binary (base 2), not decimal.

✅ Solution:

from decimal import Decimal
print(Decimal('0.1') + Decimal('0.1') + Decimal('0.1') - Decimal('0.3'))  # 0.0

🔹 12. Decimal & Context
from decimal import Decimal, getcontext

getcontext().prec = 5   # set precision

x = Decimal(1) / Decimal(7)
print(x)  # 0.14286

🔹 13. Type Casting
print(int(3.9))       # 3
print(float(3))       # 3.0
print(complex(2))     # (2+0j)
print(str(123))       # '123'

🔹 14. Operator Precedence (Highest → Lowest)

() Parentheses

** Exponent

+x, -x, ~x Unary operators

*, /, //, %

+, -

<<, >>

&

^

|

==, !=, >, <, >=, <=

print(2 + 3 * 4)     # 14 (not 20)
print((2 + 3) * 4)   # 20

🔹 15. Summary Table
Category	      Examples / Functions
Arithmetic	        +, -, *, /, //, %, **
Comparison	        ==, !=, >, <, >=, <=
Bitwise	&,
Conversion	       bin(), oct(), hex(), int('64', 8)
Libraries	       math, cmath, random, decimal
Complex numbers	real, imag, conjugate, abs
Precision handling	Decimal, getcontext()
Casting	int(), float(), complex(), str()


## 🔹 16. Interview Q&A

Q1: Why is (0.1 + 0.1 + 0.1) - 0.3 not exactly zero?
👉 Because floats are stored in binary, some decimals can’t be represented exactly (0.1 is repeating in base 2).

Q2: How to fix floating-point precision errors?
👉 Use decimal.Decimal or fractions.Fraction.

Q3: Difference between / and //?
👉 / → floating-point division, // → floor division.

Q4: Is Python int limited by size?
👉 No, Python’s int is arbitrary precision (only limited by memory).

Q5: What’s the difference between repr() and str()?
👉 repr() is unambiguous (for debugging), str() is user-friendly.

Q6: How does Python handle complex numbers?
👉 Built-in type complex, operations supported natively, and advanced with cmath.