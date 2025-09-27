🐍 Python Itertools, Iterables & Iterators
1. 🔹 What is itertools?

itertools is a Python module that provides a set of fast, memory-efficient tools for working with iterators.

It helps in:

Infinite looping (count, cycle, repeat)

Combinations & permutations (combinations, permutations, product)

Filtering (filterfalse, dropwhile, takewhile)

Grouping (groupby)

Chaining & merging iterables (chain, zip_longest)

👉 Think of itertools as advanced tools for looping.

import itertools

# Example: cycle
count = 0
for item in itertools.cycle(['A', 'B']):
    print(item)
    count += 1
    if count == 5:
        break


Output:

A
B
A
B
A

2. 🔹 What is an Iterable?

Any object that can return its elements one at a time.

Examples: list, tuple, string, range, file objects, dict, set.

mylist = [1, 2, 3]
for x in mylist:
    print(x)   # ✅ works because list is iterable

3. 🔹 What is an Iterator?

An object with __iter__() and __next__() methods.

You can get next value using next(iterator) until StopIteration is raised.

nums = [10, 20, 30]
it = iter(nums)  # convert list into iterator
print(next(it))  # 10
print(next(it))  # 20
print(next(it))  # 30

4. 🔹 Files as Iterables

A file object is iterable line by line.

Memory-efficient: reads one line at a time instead of entire file.

with open("data.txt", "r") as f:
    for line in f:   # file is iterable
        print(line.strip())

5. 🔹 List vs File as Iterables
Feature	List	File
Storage	Stored fully in memory	Reads lazily, line by line
Access	Random access (via index)	Sequential (line by line only)
Example	[1,2,3] → direct iteration	open("file.txt") → iterate lines
6. 🔹 Iterables with range()

range() is an iterable, but lazy (doesn’t store all numbers in memory).

Good for large sequences.

for i in range(5):
    print(i)   # 0 1 2 3 4

7. 🔹 Dictionary as Iterable

Iterating gives keys by default.

You can also iterate over values or items (key-value pairs).

d = {"a": 1, "b": 2, "c": 3}

for key in d:       # keys
    print(key)

for value in d.values():   # values
    print(value)

for k, v in d.items():     # pairs
    print(k, v)

8. 🔹 Useful itertools Functions
8.1 Infinite Iterators
from itertools import count, cycle, repeat

for i in count(5, 2):   # start=5, step=2
    if i > 15: break
    print(i)   # 5, 7, 9, 11, 13, 15

for i in repeat("Hi", 3):  # repeat 3 times
    print(i)

8.2 Combinatorics
from itertools import permutations, combinations, product

print(list(permutations([1,2,3], 2)))
# [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]

print(list(combinations([1,2,3], 2)))
# [(1, 2), (1, 3), (2, 3)]

print(list(product([1,2], [3,4])))
# [(1,3), (1,4), (2,3), (2,4)]

8.3 Chaining
from itertools import chain

print(list(chain([1,2], [3,4], [5])))
# [1, 2, 3, 4, 5]

9. 🔹 Interview Questions & Answers
Q1. What is the difference between iterable and iterator?

👉 Iterable: an object you can loop over (like list, dict, range).
👉 Iterator: object with __next__() method that gives next item.

Q2. Is a file object iterable or an iterator?

File is both iterable and iterator because you can loop over it and call next().

f = open("data.txt")
print(next(f))   # reads first line

Q3. Why use itertools?

For efficient looping with less memory usage (doesn’t create full lists in memory).

Useful in combinatorics, permutations, data grouping.

Q4. Difference between range and list(range(...))?

range → iterable (lazy, memory efficient).

list(range(...)) → stores all numbers in memory.

Q5. Can dictionary be directly used with next()?

No, dictionary is iterable but not iterator.

Need iter() first:

d = {"a":1,"b":2}
it = iter(d)
print(next(it))   # a
print(next(it))   # b

Q6. How does itertools.groupby() work?

Groups consecutive items with the same key.

from itertools import groupby

data = [1,1,2,2,2,3,1,1]
for k, g in groupby(data):
    print(k, list(g))

# 1 [1, 1]
# 2 [2, 2, 2]
# 3 [3]
# 1 [1, 1]


✅ In summary:

Iterable: object you loop over.

Iterator: gives next item (__next__).

Files, lists, range, dict are iterable.

itertools provides powerful looping utilities.