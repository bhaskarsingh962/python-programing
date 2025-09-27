📄 Python Mutability Notes (mutable_vs_immutable.md)
# Python: Mutable vs Immutable Objects

---

## 1. What is Mutability?

- **Mutable object** → Can be changed **after creation** (content can be modified without changing memory address).
- **Immutable object** → Cannot be changed **after creation** (any modification creates a **new object in memory**).

---

## 2. How it Works in Python

Python stores objects in memory with an **ID** (like a memory address).  
Use `id(obj)` to check this.

### Example: Immutable (Integer)

```python
x = 10
print(id(x))   # e.g. 140735

x = x + 1
print(id(x))   # different id → new object created


👉 When we changed x, Python created a new integer object.

Example: Mutable (List)
lst = [1, 2, 3]
print(id(lst))   # e.g. 160824

lst.append(4)
print(id(lst))   # same id → modified in-place


👉 The list changed without creating a new object.

3. Common Data Types
Immutable (cannot change)	Mutable (can change)
int	                            list
float	                        dict
bool	                        set
str	                          bytearray
tuple	                     user-defined classes (by design)
frozenset	
bytes	


4. Structural Diagram
Immutable Example (str)
x = "hello"
        ┌───────────┐
x ────▶ │  "hello"  │   id: 1001
        └───────────┘

x = x + " world"
        ┌───────────────┐
x ────▶ │ "hello world" │   id: 2002
        └───────────────┘


🔹 New object created → old one discarded (if no reference remains).

Mutable Example (list)
lst = [1, 2, 3]
        ┌────────────┐
lst ─▶ │ [1, 2, 3]  │   id: 3003
        └────────────┘

lst.append(4)
        ┌────────────────┐
lst ─▶ │ [1, 2, 3, 4]   │   id: 3003 (same)
        └────────────────┘


🔹 Same object modified in-place.

5. Special Cases

Tuple is immutable, but can hold mutable objects inside:

t = (1, [2, 3])
t[1].append(4)
print(t)   # (1, [2, 3, 4])  ✅ inner list modified

6. Interview Q&A

Q1: What is the difference between mutable and immutable objects?
A: Mutable objects can be modified after creation (same memory id), immutable objects create a new object when modified.

Q2: Why are strings immutable in Python?
A: For efficiency, security, and memory sharing (string interning). Immutable strings prevent accidental modifications.

Q3: Is a tuple always immutable?
A: Tuple structure is immutable, but if it contains mutable elements (like lists), those elements can still change.

Q4: How to make a custom class immutable?
A: Override __setattr__ to prevent attribute changes, or use @dataclasses.dataclass(frozen=True).

Q5: Which are hashable in Python?
A: Immutable objects are hashable (e.g., str, int, tuple if all items are immutable). Mutable objects like list or dict are not hashable.

✅ Summary:

Mutable = list, dict, set, bytearray

Immutable = int, float, bool, str, tuple, frozenset, bytes

Use id() to check memory reference.

Strings/tuples are immutable → safer for keys in dict/set.


 

