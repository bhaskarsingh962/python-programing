📘 Python Memory, References, Mutability & Garbage Collection
## 🔹 1. How Data is Stored in Python

In Python, variables don’t store values directly.

They store references (pointers) to objects in memory (heap).

The actual object lives in memory, the variable just points to it.

Example
x = 10   # 'x' points to an integer object 10
y = x    # 'y' points to the SAME integer object

print(id(x), id(y))  # same address


✅ Both x and y point to the same memory object.

## 🔹 2. Mutable vs Immutable

Immutable objects: Cannot be changed once created.
(int, float, bool, str, tuple, frozenset, bytes)

Mutable objects: Can be modified in place.
(list, dict, set, bytearray, user-defined classes)

Example
# Immutable
a = "hello"
b = a
a = a + " world"   # creates NEW string object
print(a)  # hello world
print(b)  # hello

# Mutable
li1 = [1, 2]
li2 = li1
li1[0] = 99
print(li1)  # [99, 2]
print(li2)  # [99, 2]  <-- changed too

## 🔹 3. Copying Objects
Case 1: Assignment → Same Reference
li1 = [1, 2]
li2 = li1   # both refer to same object
li1[0] = 100
print(li1, li2)  # [100, 2] [100, 2]

Case 2: Shallow Copy → New Container, Same Elements
import copy

li1 = [[1, 2], [3, 4]]
li2 = copy.copy(li1)  # shallow copy

li1[0][0] = 99
print(li1)  # [[99, 2], [3, 4]]
print(li2)  # [[99, 2], [3, 4]]  <-- inner list shared

Case 3: Deep Copy → Fully Independent
import copy

li1 = [[1, 2], [3, 4]]
li2 = copy.deepcopy(li1)  # deep copy

li1[0][0] = 99
print(li1)  # [[99, 2], [3, 4]]
print(li2)  # [[1, 2], [3, 4]]  <-- unaffected

## 🔹 4. Garbage Collection in Python

Python uses Automatic Garbage Collection (reference counting + cyclic GC).

When an object’s reference count drops to 0, it becomes unreachable → eligible for collection.

Cyclic garbage collector cleans up reference cycles (e.g., circular linked objects).

You can force garbage collection manually:

import gc

gc.collect()  # forces garbage collection


⚠️ Like Java, it’s not guaranteed immediately — GC runs when needed.

## 🔹 5. Rules for References & Copies in Python

Variables store references, not actual objects.

Assignment (=) → new variable points to same object.

Immutable objects → any change creates a new object.

Mutable objects → changes reflect in all references.

copy.copy() → shallow copy, inner objects shared.

copy.deepcopy() → deep copy, fully independent.

Garbage Collection → automatic, can request via gc.collect().

## 🔹 6. Visual Diagram
Case 1: Assignment
li1 ─┐
     └──▶ [ 1, 2 ]  (same object in heap)
li2 ─┘

Case 2: Shallow Copy
li1 ──▶ [[ 1, 2 ], [ 3, 4 ]]   (outer list different, inner lists same)
li2 ──▶ [[ 1, 2 ], [ 3, 4 ]]

Case 3: Deep Copy
li1 ──▶ [[ 1, 2 ], [ 3, 4 ]]
li2 ──▶ [[ 1, 2 ], [ 3, 4 ]]  (completely independent)

## 🔹 7. Interview Questions & Answers

## Q1: Is Python pass-by-value or pass-by-reference?
👉 Trick: Python uses pass-by-object-reference (or pass-by-assignment). The reference to the object is passed, not the actual object itself.

## Q2: Why is string immutable in Python?
👉 For memory optimization, security (hashing in dict/set), and performance.

## Q3: Difference between shallow copy and deep copy in Python?
👉 Shallow copy copies outer object only, deep copy duplicates everything recursively.

## Q4: How does garbage collection work in Python?
👉 Automatic using reference counting + cyclic garbage collector. You can trigger manually with gc.collect().

## Q5: Why changes in one list reflect in another?
👉 Because both variables point to the same mutable object in memory.





what is number in python explain evrything about them
all opration in number opration and operators 
reper str print  diff
comparistion operation in number
chain comparision
import libirary for numbr like math all the method
complex number operation
octal number opeation
binary
hexa
int('64', 8)
int('45',16)
bitwise
import random operation
(0.1+0.1+0.1) - 0.3 why wrong
from decimal import Decimal
decimal contaxt library
operation prcidence
type casting
explain all these things in number iwant complete basic to advance understanding n number make proper notes in .md if somthing is missing please add also add short example for simplle thing and which ever is complex things make proper example for them