📘 Python Set – Complete Notes
## 🔹 1. What is a Set?

Set is an unordered collection of unique, immutable elements.
Implemented using hash tables internally.
Mutable → you can add/remove elements (but elements themselves must be immutable).
Unindexed → you cannot access elements using an index (like s[0] ).

s = {1, 2, 3, 3}
print(s)  # {1, 2, 3}

## 🔹 2. Creating Sets
s1 = {1, 2, 3}                 # using {}
s2 = set([1, 2, 3, 4])         # from list
s3 = set("hello")              # from string → {'h', 'e', 'l', 'o'}
empty = set()                  # empty set (not {})



## 🔹 3. Modifying Sets

Sets allow adding and removing elements.

s = {1, 2, 3}
s.add(4)           # Add one element
print(s)           # {1, 2, 3, 4}

s.update([5, 6])   # Add multiple elements
print(s)           # {1, 2, 3, 4, 5, 6}

s.remove(3)        # Remove element (Error if not found)
print(s)           # {1, 2, 4, 5, 6}

s.discard(10)      # Safe remove (no error if not found)
print(s)           # {1, 2, 4, 5, 6}



⚠️ {} creates a dict, not a set.

## 🔹 3. Properties of Sets

Unordered → no index access (s[0] ❌).
Unique elements → duplicates removed.
Mutable container → can add/remove.
Immutable elements only → e.g. numbers, strings, tuples allowed; lists/dicts not allowed.
s = {1, 2, (3,4)}
print(s)  # {1, 2, (3, 4)}


## 🔹 4. Basic Operations
s = {1, 2, 3}

# Add element
s.add(4)
print(s)  # {1, 2, 3, 4}

# Remove element
s.remove(2)    # KeyError if not found
s.discard(10)  # No error if not found
print(s)

# Pop (removes random element)
print(s.pop())

# Clear
s.clear()
print(s)  # set()

## 🔹 5. Set Mathematical Operations
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)   # Union {1,2,3,4,5,6}
print(A & B)   # Intersection {3,4}
print(A - B)   # Difference {1,2}
print(A ^ B)   # Symmetric Difference {1,2,5,6}

## 🔹 6. Comparison Operations
A = {1,2,3}
B = {1,2,3,4}

print(A == B)   # False
print(A < B)    # True (subset)
print(B > A)    # True (superset)


## Methods:

A.issubset(B)       # True
B.issuperset(A)     # True
A.isdisjoint({5})   # True

## 🔹 7. Iteration
for item in {1, 2, 3}:
    print(item)

## 🔹 8. Built-in Functions with Sets
s = {1, 2, 3, 4}
print(len(s))     # 4
print(min(s))     # 1
print(max(s))     # 4
print(sum(s))     # 10
print(2 in s)     # True

## 🔹 9. Frozenset (Immutable Set)

Immutable version of set.
Can be used as a key in dictionaries or inside other sets.
fs = frozenset([1, 2, 3])
print(fs)

# fs.add(4) ❌ → AttributeError

🔹 10. Copying Sets
A = {1, 2, 3}
B = A            # reference (both same object)
C = A.copy()     # shallow copy (independent)

A.add(4)
print(B)  # {1,2,3,4}
print(C)  # {1,2,3}

## 🔹 11. Set Comprehension
s = {x**2 for x in range(5)}
print(s)  # {0,1,4,9,16}



similary for string
hopping and slice method all the operation like for negative and postive value
all the methods which can apply in string
replce strip slice split find count
formating 
scip char r
list to string 







###########################################################################################

## 🔹 12. Interview Q&A

Q1: Why can’t sets contain lists or dictionaries?
👉 Because sets require hashable (immutable) elements, and lists/dicts are mutable.

Q2: Difference between remove() and discard() in sets?
👉 remove() raises KeyError if element not found, discard() does nothing.

Q3: How is a set implemented in Python?
👉 Using hash tables → O(1) average time for add, remove, lookup.

Q4: Can we have a set of sets?
👉 No, because sets are mutable (unhashable). But you can use frozenset inside a set.

s = {frozenset([1,2]), frozenset([3,4])}
print(s)  # {frozenset({1, 2}), frozenset({3, 4})}


Q5: When would you use sets over lists?
👉 When you need unique elements and fast membership testing.

## 🔹 13. Summary Table
Operation	                  Syntax / Example
Union	                  `A
Intersection	           A & B / A.intersection(B)
Difference	               A - B / A.difference(B)
Symmetric Difference	   A ^ B / A.symmetric_difference(B)
Subset/Superset	           A < B, A > B
Immutable Set	           frozenset([1,2,3])
Add/Remove	               add(), remove(), discard()
Copy	                   copy()












