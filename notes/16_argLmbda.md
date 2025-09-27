*args

**kwargs

lambda

yield

These are must-know for interviews 🚀.
I’ll explain them in detail (Markdown style) with examples, differences, and interview Q&A.

🐍 Python: *args, **kwargs, lambda, yield
1. 🔹 *args (Arbitrary Positional Arguments)

Lets a function accept any number of positional arguments.

Inside the function, they are stored as a tuple.

def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3))        # 6
print(add_all(10, 20, 30, 40)) # 100


👉 Use *args when you don’t know how many arguments will be passed.

2. 🔹 **kwargs (Arbitrary Keyword Arguments)

Lets a function accept any number of keyword arguments.

Inside the function, they are stored as a dictionary.

def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} = {value}")

print_details(name="Bhaskar", age=23, city="Delhi")


Output:

name = Bhaskar
age = 23
city = Delhi


👉 Use **kwargs when you want flexible named arguments.

3. 🔹 Mixing args and kwargs

You can use both together:

def demo(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

demo(1, 2, 3, name="Bhaskar", role="Dev")


Output:

args: (1, 2, 3)
kwargs: {'name': 'Bhaskar', 'role': 'Dev'}


⚡ Order matters:
def func(positional, *args, default=0, **kwargs):

4. 🔹 lambda (Anonymous Functions)

Creates one-line, unnamed functions.

Syntax: lambda arguments: expression

cube = lambda x: x**3
print(cube(4))  # 64

add = lambda a, b: a + b
print(add(3, 5))  # 8


👉 Commonly used with map(), filter(), sorted():

nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, nums))
print(squares)   # [1, 4, 9, 16, 25]

5. 🔹 yield (Generators)

Turns a normal function into a generator.

Instead of return (which ends the function), yield pauses and saves the function’s state.

You can then continue from where it left off.

def my_gen():
    yield 1
    yield 2
    yield 3

g = my_gen()
print(next(g))  # 1
print(next(g))  # 2
print(next(g))  # 3


👉 More practical:

def even_numbers(limit):
    for i in range(0, limit+1, 2):
        yield i

for num in even_numbers(10):
    print(num)


Output:

0
2
4
6
8
10


⚡ yield is memory efficient → doesn’t store all values at once like a list.

📌 Interview Questions
Q1. What’s the difference between *args and **kwargs?

*args → tuple of positional arguments.

**kwargs → dictionary of keyword arguments.

Q2. When to use lambda instead of def?

Use lambda for short, throwaway functions (one line).

Use def for reusable, complex functions.

Q3. Difference between return and yield?

return → ends function, gives a value.

yield → pauses function, returns a generator object, continues later.

Q4. Why are generators (yield) better than lists sometimes?

Generators are lazy → generate values on demand.

Lists store everything in memory at once (not efficient for huge data).

Q5. Example: Write a function that accepts any number of numbers and returns the sum of only even numbers.
def sum_even(*args):
    return sum(x for x in args if x % 2 == 0)

print(sum_even(1, 2, 3, 4, 5, 6))  # 12


✅ Summary

*args → variable-length positional args (tuple).

**kwargs → variable-length keyword args (dict).

lambda → short anonymous function.

yield → creates generator, saves memory.