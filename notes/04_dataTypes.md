# Python Data Types — Overview

---

## 1. Number
- **Types:** `int`, `float`, `complex`, `bool`, `Decimal`, `Fraction`
- **Examples:**
  ```python
  a = 1234          # int
  b = 3.1415        # float
  c = 3 + 4j        # complex
  d = 0b111         # binary
  e = 0xFF          # hexadecimal
  f = Decimal('2.5')
  g = Fraction(1, 3)


## 2. String
Ordered, immutable sequence of characters.

Examples:

python
Copy code
s1 = 'spam'
s2 = "Bob's"
s3 = b'a\x01c'       # bytes
s4 = u'sp\x4cm'      # unicode


## 3. List
Ordered, mutable collection.

Examples:

python
Copy code
lst = [1, 2, 'three', 4.5]
lst2 = list(range(5))


## 4. Tuple
Ordered, immutable collection.

Examples:

python
Copy code
t1 = (1, 'spam', 4, 'U')
t2 = tuple('spam')


## 5. Dictionary
Key–value pairs, mutable.

Examples:

python
Copy code
d1 = {'food': 'spam', 'taste': 'yum'}
d2 = dict(hours=10, day='Mon')


## 6. Set
Unordered collection of unique elements.

Examples:

python
Copy code
s1 = set('abc')      # {'a', 'b', 'c'}
s2 = {'a', 'b', 'c'} # literal
Immutable version: frozenset

python
Copy code
fs = frozenset([1, 2, 3])


## 7. File Objects
Represent opened files.

Examples:

python
Copy code
f1 = open('eggs.txt')                 # text mode
f2 = open(r'C:\ham.bin', 'wb')        # binary mode



## 8. Boolean
Subclass of int → values: True (1), False (0).

Examples:

python
Copy code
flag = True



## 9. None
Represents absence of value.

Example:

python
Copy code
x = None



## 10. Functions, Modules, Classes
Python treats everything as an object, including functions, modules, and user-defined classes.

Examples:

python
Copy code
def add(x, y): return x + y
import math

## class Person: pass

## a. Bytes & Bytearray
bytes: Immutable sequence of bytes.

bytearray: Mutable sequence of bytes.

Example:

python
Copy code
b = b"hello"             # bytes
ba = bytearray(b"world") # mutable
b. Range
Immutable sequence of numbers.

Example:

python
Copy code
r = range(5)  # 0,1,2,3,4
c. Memoryview
Provides memory access to other binary objects.

Example:

python
Copy code
mv = memoryview(b'hello')




Category	  Data Types
Numeric	      int, float, complex, Decimal, Fraction, bool
Sequence	  str, list, tuple, bytes, bytearray, range
Mapping	      dict
Set Types	  set, frozenset
Other	      None, file, memoryview, function, class, module


data type persent inn memory refrence not in variab;
how garbage collector work forcefully or automatically
 