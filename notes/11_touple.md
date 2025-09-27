## Python Tuple – Complete Guide


## 1. What is a Tuple?

A tuple is an ordered collection of elements.
Elements can be of any data type.
Immutable – once created, you cannot modify, add, or remove elements.
Tuples use parentheses () instead of square brackets.

Example:

my_tuple = (10, 20, "Hello", 3.14)
print(my_tuple)        # (10, 20, 'Hello', 3.14)
print(my_tuple[2])     # Hello
print(my_tuple[-1])    # 3.14

## 2. Why Use Tuples?

Immutability – protects data from accidental changes.
Faster than lists – because tuples are immutable, operations are slightly faster.
Hashable – tuples can be used as keys in dictionaries (lists cannot).
Function returns – functions often return multiple values as tuples.

## 3. Creating Tuples
# Normal tuple
t1 = (1, 2, 3)

# Mixed types (heterogeneous)
t2 = (1, "Hello", 3.14, True)

# Nested tuple
t3 = (1, (2, 3), [4,5])

# Single element tuple (requires comma!)
t4 = (5,)
print(type(t4))  # <class 'tuple'>

# Empty tuple
empty = ()

## 4. Accessing & Slicing Tuples

Similar to lists:

t = (0, 1, 2, 3, 4, 5)
print(t[0])      # 0
print(t[-1])     # 5
print(t[2:5])    # (2,3,4)
print(t[:3])     # (0,1,2)
print(t[::2])    # (0,2,4)
print(t[::-1])   # (5,4,3,2,1,0)

## 5. Tuple Methods

Tuples have very few methods because they are immutable:
Method	Example	Description
count(x)	t.count(2)	Count occurrences of x
index(x)	t.index(3)	Return first index of x

Example:

t = (1,2,3,2,4)
print(t.count(2))  # 2
print(t.index(3))  # 2

## 6. Looping Through Tuples
t = (10, 20, 30)

# Loop through elements
for val in t:
    print(val)

# Loop with index
for i in range(len(t)):
    print(f"Index {i} -> {t[i]}")
    
   ## this is called an f-string (formatted string literal), introduced in Python 3.6+.
The f before the string allows you to embed Python expressions inside curly braces {} directly in the string.
It’s faster and cleaner than concatenating strings or using % formatting.


## 7. Tuple Immutability Examples

Cannot change elements:

t = (1,2,3)
# t[0] = 10   -> TypeError: 'tuple' object does not support item assignment

# Mutable objects inside tuple: If a tuple contains a mutable object (like a list), the mutable object itself can be changed, but the tuple will still reference the same object.

t = (1, [2,3], 4)
t[0] = 10 → ❌ Error (cannot change first element)
t[1][0] = 20 → ✅ Allowed (the list inside the tuple is mutable)

Can contain mutable elements (like lists):

t = (1, [2,3], 4)
t[1][0] = 20
print(t)  # (1, [20,3], 4)


So immutability applies to the tuple itself, not the mutable objects inside it.

## 8. Tuple vs List
Feature	                            List	                            Tuple
Syntax	                           [1,2,3]	                           (1,2,3)
Mutable	                            ✅ Yes	                          ❌ No
Ordered	                            ✅ Yes	                          ✅ Yes
Indexing	                        ✅ Yes	                          ✅ Yes
Methods	                            Many	                            Few
Iteration	                       ✅ Yes	                          ✅ Yes
Heterogeneous	                      ✅ Yes	                          ✅ Yes
Can be dict key	                    ❌ No	                          ✅ Yes
Performance	                        Slower	                            Faster
Use Case	                      Changeable data	           Fixed data / keys / performance


## 9. Common Use Cases of Tuples

Return multiple values from a function
def get_student():
    return "Bhaskar", 25, 3.9

name, age, gpa = get_student()


## Use as dictionary keys

locations = { (10,20): "Point A", (5,5): "Point B" }
print(locations[(10,20)])  # Point A
Immutable group of values – prevents accidental modification.


# ##############################################################################################

## 10. Interview Questions on Tuples

Difference between tuple and list – explain mutability, performance, and use cases.
Why is a tuple faster than a list? – immutable objects allow Python to optimize storage.
Can a tuple contain a list? – yes, tuple can contain mutable objects.
Unpacking tuples

t = (1,2,3)
a,b,c = t

Swap two variables using tuple

a, b = 10, 20
a, b = b, a
