## 1. What is a List?

A list is an ordered, mutable, collection of items.
Can contain mixed data types (numbers, strings, other lists…).
Uses square brackets [].

my_list = [10, "Hello", 3.14, True]
print(my_list[1])   # Hello
print(my_list[-1])  # True


## Key Properties:

Feature	       List 	 String  	               Dictionary
Ordered	       ✅ Yes	✅ Yes	                Python 3.7+ ✅
Mutable    	   ✅ Yes	❌ No	                ✅ Yes
Indexing	   ✅ Yes	✅ Yes	                ❌ (use keys)
Heterogeneous	✅ Yes	✅ No (only chars)	    ✅ Yes
Iteration	    ✅ Yes	✅ Yes	                ✅ Yes (keys/values/items)

## A heterogeneous list is a list that contains items of different data types.
“Heterogeneous” = different type
“Homogeneous” = same type


## 2. Accessing & Slicing Lists

Just like strings:

nums = [0, 1, 2, 3, 4, 5, 6]
print(nums[0])     # 0
print(nums[-1])    # 6

# Slicing
print(nums[2:5])   # [2, 3, 4] -> index 2 to 4
print(nums[:3])    # [0, 1, 2] -> start default 0
print(nums[3:])    # [3, 4, 5, 6] -> till end
print(nums[::2])   # [0, 2, 4, 6] -> step 2
print(nums[::-1])  # [6, 5, 4, 3, 2, 1, 0] -> reverse

## 3. Modifying Lists (Mutability)

Unlike strings, lists can be changed:

nums[0] = 100
print(nums)  # [100, 1, 2, 3, 4, 5, 6]

# Adding elements
nums.append(7)        # Add at end
nums.insert(2, 200)   # Insert 200 at index 2
nums.extend([8, 9])   # Add multiple elements
print(nums)           # [100, 1, 200, 2, 3, 4, 5, 6, 7, 8, 9]

# Removing elements
nums.pop()           # Removes last element
nums.pop(2)          # Removes element at index 2
nums.remove(2)       # Removes first occurrence of 2
nums.clear()         # Removes all elements

## 4. List Methods (With Examples)
Method	            Example	           Description
append(x)	      nums.append(10)	        Add element at end
extend(iterable)	nums.extend([1,2])	    Add multiple elements
insert(i,x)	      nums.insert(1, 99)	    Insert element at index i
remove(x)	      nums.remove(2)	        Remove first occurrence of x
pop(i)	          nums.pop(1)	            Remove element at index i (default last)
index(x)	      nums.index(10)	        Return first index of x
count(x)	      nums.count(10)	        Count occurrences of x
sort()	          nums.sort()	            Sort list ascending
sort(reverse=True)	nums.sort(reverse=True)	Sort descending
reverse()	      nums.reverse()	        Reverse list in place
copy()	          new_list = nums.copy()	Shallow copy of list
clear()	           nums.clear()   	        Remove all elements

Example:

nums = [3, 1, 4, 1, 5]
nums.sort()          # [1, 1, 3, 4, 5]
nums.reverse()       # [5, 4, 3, 1, 1]
print(nums.count(1)) # 2
print(nums.index(4)) # 1


## 5. Looping Through Lists
Basic for loop
nums = [1, 2, 3, 4, 5]
for n in nums:
    print(n)

Loop with index
for i in range(len(nums)):
    print(f"Index {i} -> {nums[i]}")

Nested list
matrix = [[1,2,3],[4,5,6]]
for row in matrix:
    for val in row:
        print(val)

List comprehension (Pythonic)
squared = [x**2 for x in nums]
even_nums = [x for x in nums if x%2==0]

## 6. Copying Lists

Shallow copy vs Deep copy
import copy

lst1 = [[1,2],[3,4]]
lst2 = lst1.copy()          # Shallow copy
lst3 = copy.deepcopy(lst1)  # Deep copy

lst1[0][0] = 99
print(lst2)  # [[99,2],[3,4]] -> affected
print(lst3)  # [[1,2],[3,4]] -> unaffected

## 7. Lists in Functions
def modify(lst):
    lst.append(100)

nums = [1,2,3]
modify(nums)
print(nums)  # [1,2,3,100] -> list is mutable






## ####################################################################

## 8. Interview Questions on Lists

Reverse a list
nums[::-1]      # slicing
nums.reverse()  # in place
list(reversed(nums))  # returns new list


Remove duplicates

nums = [1,2,2,3,3,3]
list(set(nums))  # [1,2,3] (unordered)
# To maintain order
list(dict.fromkeys(nums))  # [1,2,3]


Find max/min without built-ins

nums = [4,2,9,1]
max_val = nums[0]
for n in nums:
    if n > max_val:
        max_val = n
print(max_val)  # 9


Merge two lists

a = [1,2]
b = [3,4]
merged = a + b
a.extend(b)


Sort list without .sort()

nums = [3,1,4,2]
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i] > nums[j]:
            nums[i], nums[j] = nums[j], nums[i]
print(nums)  # [1,2,3,4]


Explain shallow vs deep copy

Shallow copy copies outer list, inner lists still reference same objects.

Deep copy copies all nested objects recursively.

Explain mutability

Lists can be modified in-place.

Strings are immutable → any modification creates a new string.