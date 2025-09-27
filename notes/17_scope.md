## Scope & Closure in Python
## 1. 🔹 Scope in Python

Scope = region where a variable is accessible.
Python follows the LEGB Rule:

L → Local (inside current function)
E → Enclosing (inside outer function, if nested functions exist)
G → Global (defined at top level of a script/module)
B → Built-in (Python reserved names like len, sum)

Example: Scope (LEGB)
x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(x)  # local
    
    inner()
    print(x)  # enclosing

outer()
print(x)  # global


Output:

local
enclosing
global

## Modifying Global Variable

Use global keyword:
x = 10

def change():
    global x
    x = 20

change()
print(x)  # 20

## Modifying Enclosing Variable

## Use nonlocal keyword:

def outer():
    x = "outer"
    def inner():
        nonlocal x
        x = "inner"
    inner()
    print(x)

outer()  # inner

## 2. 🔹 Closure in Python

👉 A closure happens when a nested function remembers variables from its enclosing scope, even if the outer function has finished executing.

Example: Closure
def outer(msg):
    def inner():
        print("Message:", msg)  # msg is remembered
    return inner

f = outer("Hello Bhaskar")
f()   # Message: Hello Bhaskar


## Here, inner is a closure.
## It "remembers" msg from outer, even though outer has finished running.

Practical Example: Function Factory
def power(exp):
    def calc(n):
        return n ** exp
    return calc

square = power(2)   # closure for exp=2
cube = power(3)     # closure for exp=3

print(square(5))  # 25
print(cube(5))    # 125

## Closures vs Normal Functions
Normal function → needs arguments each time.
Closure → remembers environment (variables) automatically.





## 3. 🔹 Interview Questions
Q1. What is scope in Python?

👉 The region where a variable is accessible (LEGB rule: Local, Enclosing, Global, Built-in).

Q2. What is a closure?

👉 A closure is a function defined inside another function that remembers variables from the outer function’s scope, even after the outer function is done.

Q3. Difference between global and nonlocal?

global → modifies variables in global scope.

nonlocal → modifies variables in enclosing (non-global) scope.

Q4. Give a real-world use case of closures.

Event handling / callbacks:

def logger(msg):
    def log():
        print("Log:", msg)
    return log

error_log = logger("Error happened")
error_log()   # Log: Error happened


Data hiding (encapsulation without classes).

Q5. Can closures replace classes?

For simple stateful behavior, yes (like function factories).

For complex behavior, classes are better.

✅ Summary

Scope → Where variable is accessible (LEGB).

Closure → Nested function that remembers outer scope values even after outer function ends.

Use global and nonlocal to modify outer variables.