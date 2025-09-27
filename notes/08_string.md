📘 Python String – Complete Notes
## 🔹 1. What is a String?

A string in Python is a sequence of characters
Written in 
single quotes '...', 
double quotes "...", or 
triple quotes '''...''' / """...""".
Strings are immutable → once created, cannot be changed.

s1 = 'hello'
s2 = "world"
s3 = '''multi
line string'''

## sorting string - immutable cant sort directly
Convert back to string
s_sorted = "".join(sorted(s))
In Python, strings cannot be changed after creation.
So there’s no method like s.sort() for strings (unlike lists).

## 🔹 2. String Indexing & Slicing
✅ Indexing
Characters accessed using index s[i].
Index starts at 0 (left to right).
Negative indexing allowed (right to left).

s = "Python"
print(s[0])   # P
print(s[-1])  # n

✅ Slicing [start:end:step]

Extracts substring.
start = inclusive, end = exclusive.
Supports hopping (step).
s = "Python"

print(s[0:4])     # 'Pyth' (index 0 to 3)
print(s[:3])      # 'Pyt'
print(s[2:])      # 'thon'
print(s[::2])     # 'Pto' (step 2 → hopping)
print(s[::-1])    # 'nohtyP' (reverse)
print(s[1:5:2])   # 'yh' (index 1,3)

## 🔹 3. String Operations
a = "Hello"
b = "World"

print(a + b)     # Concatenation → HelloWorld
print(a * 3)     # Repetition → HelloHelloHello
print("H" in a)  # True
print("z" not in a)  # True

## 🔹 4. String Methods
Case Conversion
s = "hello world"
print(s.upper())      # HELLO WORLD
print(s.lower())      # hello world
print(s.title())      # Hello World
print(s.capitalize()) # Hello world
print(s.swapcase())   # HELLO WORLD -> hello world

## Search & Count
s = "banana"
print(s.find("na"))    # 2 (first occurrence)
print(s.rfind("na"))   # 4 (last occurrence)
print(s.index("ba"))   # 0
print(s.count("a"))    # 3


⚠️ Difference → find() returns -1 if not found, but index() raises error.

## Replace
s = "I like Java"
print(s.replace("Java", "Python"))  # I like Python

## Strip
s = "   hello   "
print(s.strip())   # 'hello'
print(s.lstrip())  # 'hello   '
print(s.rstrip())  # '   hello'

## Split & Join
s = "apple,banana,cherry"
print(s.split(","))     # ['apple', 'banana', 'cherry']

words = ['I', 'love', 'Python']
print(" ".join(words))  # I love Python

## Checking Methods
s = "Python3"
print(s.isalpha())   # False (contains digit)
print(s.isdigit())   # False
print("123".isdigit()) # True
print(s.isalnum())   # True
print("hello".islower()) # True
print("HELLO".isupper()) # True
print("   ".isspace())   # True

## 🔹 5. Escape Characters
print("Hello\nWorld")   # newline
print("Hello\tWorld")   # tab
print("Hello \"World\"") # quotes
print("C:\\path")       # backslash

## 🔹 6. String Formatting
Old Style (%)
name = "Bhaskar"
age = 22
print("My name is %s and I am %d years old" % (name, age))

str.format()
print("My name is {} and I am {}".format(name, age))
print("My name is {1} and I am {0}".format(age, name)) # index
print("My name is {n} and I am {a}".format(n=name, a=age)) # named

f-Strings (Best)
print(f"My name is {name} and I am {age}")
print(f"Next year I will be {age+1}")

## 🔹 7. Conversion Between String & List
# String → List
s = "Python"
lst = list(s)
print(lst)  # ['P','y','t','h','o','n']

# List → String
print("".join(lst))    # Python
print("-".join(lst))   # P-y-t-h-o-n

## 🔹 8. Useful Extra Methods
s = "hello world"
print(s.startswith("he")) # True
print(s.endswith("ld"))   # True
print(s.zfill(10))        # 000hello world
print("123".zfill(5))     # 00123
print("-42".zfill(5))  # -0042
print("+42".zfill(5))  # +0042


## Alignment and filling:

n = 5000
print(f"{n:>10}")   # right-aligned width 10, 5000 is at the right, with 6 spaces on the left
print(f"{n:<10}")   # left-aligned width 10, 5000 is at the left, 6 spaces on the right
print(f"{n:^10}")   # center-aligned width 10, 5000 is in the center, 3 spaces left and 3 spaces right



## 🔹 9. Iterating Over String
s = "Python"
for ch in s:
    print(ch)

## 🔹 10. Strings are Immutable
s = "hello"
# s[0] = "H" - TypeError
s = "H" + s[1:]  # ✅ workaround
print(s)  # Hello
it makes new string and add that with H




####################################################################################################

## 🔹 11. Interview Q&A


Q1: Why are strings immutable in Python?
👉 For memory efficiency, security, and thread-safety.

Q2: Difference between isalpha(), isalnum(), and isdigit()?
👉 isalpha() → letters only, isalnum() → letters+digits, isdigit() → numbers only.

Q3: Which is faster – f-strings or format()?
👉 f-strings are faster and recommended.

Q4: How to reverse a string in Python?

s = "Python"
print(s[::-1])  # nohtyP


Q5: How to check if a string is palindrome?

s = "madam"
print(s == s[::-1])  # True

🔹 12. Summary Table
Operation	    Example
Indexing	    s[0], s[-1]
Slicing	        s[start:end:step]
Reverse	        s[::-1]
Hopping     	s[::2]
Concatenate	    "a" + "b"
Repeat      	"a"*3 → aaa
Search	        find(), index(), count()
Modify	        replace(), strip()
Split/Join	    split(), " ".join()
Check Type	    isalpha(), isdigit()
Format	        %, .format(), f-string
