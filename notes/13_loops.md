## 1. Loops in Python

## Loops are used to repeat a block of code multiple times until a condition is met. Python mainly has:

for loop – iterates over a sequence (list, tuple, string, etc.)
while loop – repeats as long as a condition is True
Loop control statements – break, continue, pass, else with loops

## 2. For Loop

Syntax:

for variable in sequence:
    # code block


## Example 1: Iterate through a list

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)


Output:
apple
banana
cherry


## Example 2: Using range()

for i in range(5):  # 0 to 4
    print(i)


Output:

0
1
2
3
4


Notes:

range(start, stop, step) → generates a sequence of numbers.
for loops are commonly used for iterating over lists, tuples, strings, dictionaries.

## Example 3: Iterating over dictionary

person = {"name": "Alice", "age": 25}
for key, value in person.items():
    print(key, ":", value)

## 3. While Loop

Syntax:
while condition:
    # code block


## Example 1: Count from 1 to 5

i = 1
while i <= 5:
    print(i)
    i += 1


Output:

1
2
3
4
5


## Example 2: Using while with user input

num = 0
while num != 5:
    num = int(input("Enter a number: "))
    print("You entered:", num)

## 4. Loop Control Statements
a) break

Stops the loop immediately.

for i in range(1, 10):
    if i == 5:
        break
    print(i)


Output:

1
2
3
4

## b) continue

Skips the current iteration and moves to the next.

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


Output:

1
2
4
5

## c) pass

Does nothing, placeholder for future code.

for i in range(5):
    pass  # will implement later

## d) else with loops

Executes if loop completes normally, without break.

for i in range(3):
    print(i)
else:
    print("Loop completed without break")


Output:

0
1
2
Loop completed without break
If a break occurs, the else is skipped.


## 5. Nested Loops

Loops inside another loop.

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


Output:

1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3

## 6. Looping with else + break example

Find prime number:
num = 7

for i in range(2, num):
    if num % i == 0:
        print("Not prime")
        break
else:
    print("Prime")


Output:
Prime

## 7. Important Points

for is used for definite iteration (known number of times).
while is used for indefinite iteration (until condition is False).
Loops can be nested.
break, continue, pass, else enhance control.

Python does not have do-while, but similar behavior can be mimicked with while True + break.




# #########################################################################

## 8. Common Interview Questions

## Print all even numbers in a list.

nums = [1,2,3,4,5,6]
for n in nums:
    if n % 2 == 0:
        print(n)


## Sum of first N natural numbers.

N = 5
sum = 0
for i in range(1, N+1):
    sum += i
print("Sum =", sum)


## Factorial using while loop.

n = 5
fact = 1
while n > 0:
    fact *= n
    n -= 1
print("Factorial =", fact)


Nested loop: multiplication table.

for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}")


## Using break to find first negative number.

nums = [2, 4, -1, 5]
for n in nums:
    if n < 0:
        print("First negative:", n)
        break

