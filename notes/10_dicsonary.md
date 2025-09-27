## Python Dictionary – Complete Guide
## 1. What is a Dictionary?

A dictionary (dict) is an unordered collection of key-value pairs.
Keys are unique and immutable (strings, numbers, tuples).
Values can be any data type, even another dictionary.
Dictionaries are mutable, so you can change/add/remove key-value pairs.

Creating a Dictionary
# Using curly braces
student = {"name": "Bhaskar", "age": 25, "GPA": 3.9, "isPassed": True}
print(student)

# Using dict() constructor
student2 = dict(name="Alice", age=22, GPA=3.7)
print(student2)

# Empty dictionary
empty_dict = {}

## Accessing Values
print(student["name"])    # Bhaskar
print(student.get("age")) # 25
# print(student["marks"]) -> KeyError
print(student.get("marks", "Not found"))  # Not found


dict[key] → direct access, gives KeyError if key not present

dict.get(key, default) → safe access, returns default if key missing

## Modifying Dictionary
# Change value
student["GPA"] = 4.0

# Add new key-value
student["branch"] = "CSE"

# Delete key-value
del student["isPassed"]
student.pop("branch")  # removes key 'branch'

# Clear all
student.clear()  # {}

## Dictionary Methods (With Examples)
## Method	                   Example	                       Description
dict.keys()	                   student.keys()	               Returns all keys
dict.values()	               student.values()	            Returns all values
dict.items()	               student.items()	            Returns key-value pairs as tuples
dict.get(key, default)	       student.get("age")	          Get value for key
dict.pop(key)	               student.pop("age")	          Remove key-value and return value
dict.popitem()	               student.popitem()	          Remove last inserted key-value pair (Python 3.7+)
dict.update(other_dict)	       student.update({"GPA": 4.0, "branch":"ECE"})	    Add/update key-value pairs
dict.clear()	               student.clear()	                Remove all items
dict.copy()	                   student.copy()	                 Shallow copy
dict.setdefault(key, default)	student.setdefault("city", "Delhi")     	Adds key with default if not present
Example of Most Methods
student = {"name": "Bhaskar", "age": 25}

# keys, values, items
print(student.keys())   # dict_keys(['name','age'])
print(student.values()) # dict_values(['Bhaskar', 25])
print(student.items())  # dict_items([('name','Bhaskar'),('age',25)])

# update
student.update({"GPA":3.9, "age":26})
print(student)  # {'name':'Bhaskar','age':26,'GPA':3.9}

# pop and popitem
student.pop("GPA")      # 3.9
student.popitem()       # removes last inserted pair

Looping Through a Dictionary
student = {"name": "Bhaskar", "age": 25, "GPA": 3.9}

# Loop keys
for key in student:
    print(key, student[key])

# Loop values
for value in student.values():
    print(value)

# Loop key-value pairs
for key, value in student.items():
    print(key, "->", value)

# Nested Dictionaries
students = {
    "s1": {"name": "Bhaskar", "age": 25},
    "s2": {"name": "Alice", "age": 22}
}

print(students["s1"]["name"])  # Bhaskar

## Mutability

Dictionaries are mutable, so you can add, remove, or change values.
Keys must be immutable (strings, numbers, tuples). Lists cannot be keys.
Heterogeneous Values
Like lists, dictionaries can be heterogeneous, i.e., values can be of different types:

student = {
    "name": "Bhaskar",
    "age": 25,
    "GPA": 3.9,
    "isPassed": True,
    "subjects": ["Math", "Physics"]
}

Common Interview Questions on Dictionaries

## Merge two dictionaries

a = {"x":1, "y":2}
b = {"y":3, "z":4}
a.update(b)  # {'x':1,'y':3,'z':4}


## Find key with max/min value

scores = {"Alice": 80, "Bob": 90, "Charlie": 85}
max_key = max(scores, key=scores.get)  # Bob
min_key = min(scores, key=scores.get)  # Alice


## Count occurrences using dict

words = ["apple", "banana", "apple"]
count = {}
for w in words:
    count[w] = count.get(w, 0) + 1
print(count)  # {'apple':2,'banana':1}


## Check if key exists

if "age" in student:
    print("Age exists")


## Dictionary comprehension

squares = {x: x**2 for x in range(5)}
print(squares)  # {0:0,1:1,2:4,3:9,4:16}
