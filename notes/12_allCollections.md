## Python Collections – Complete Comparison

Feature / Collection	List	 Tuple	 Dictionary (dict)	    Set
Definition	       Ordered collection of elements	Ordered collection of elements	Unordered collection of key-value pairs	Unordered collection of unique elements
Syntax	[1, 2, 3]	(1, 2, 3)	{"key": "value"}	{1, 2, 3}
Mutability	✅ Mutable	❌ Immutable	✅ Mutable	✅ Mutable
Order	✅ Ordered	✅ Ordered	❌ Unordered (Python 3.7+ preserves insertion order)	❌ Unordered
Indexing / Access	✅ By index	✅ By index	❌ No index, use keys	❌ No index
Duplicates Allowed	✅ Yes	✅ Yes	❌ Keys unique, values can duplicate	❌ Only unique elements
Heterogeneous Elements	✅ Yes	✅ Yes	✅ Values heterogeneous, keys immutable	✅ Yes
Hashable	❌ Not hashable	✅ Hashable if all elements hashable	Keys must be hashable, values can be anything	Elements must be hashable
Methods	append, extend, insert, remove, pop, clear, index, count, sort, reverse, copy	count, index	get, keys, values, items, pop, popitem, update, clear, setdefault, copy	add, remove, discard, pop, union, intersection, difference, clear, copy
Slicing	✅ Yes	✅ Yes	❌ No slicing	❌ No slicing
Looping	✅ Yes	✅ Yes	✅ Keys/Values/Items	✅ Yes
Performance	Slower than tuple	Faster than list (immutable)	Fast key lookup	Fast membership check
Common Use Cases	Dynamic collections, loops, storing sequence	Fixed collections, function returns, dict keys	Mapping, counting, storing structured data	Removing duplicates, membership testing, set operations
Example	lst = [1, "a", 3.5]	t = (1, "a", 3.5)	d = {"name": "Bhaskar", "age": 25}	s = {1, 2, 3}
Interview Tip	Explain mutability, slicing, list comprehension	Explain immutability, tuple as dict key, unpacking	Explain key uniqueness, merging dicts, comprehension	Explain uniqueness, set operations (union, intersection, difference)
Extra Notes
List vs Tuple

List is mutable, tuple is immutable.

Tuple is faster and can be used as dictionary keys.

Lists are used when data can change, tuples when data is fixed.

Dictionary

Key-value mapping, keys must be immutable.

Useful for counting, mapping, fast lookups.

Methods like .get() prevent KeyError.

Set

Unique elements only.

Supports mathematical operations: union, intersection, difference.

Useful for removing duplicates, membership tests.

Example Operations for Quick Reference
# List
lst = [1,2,3]
lst.append(4)
print(lst[0:2])  # [1,2]

# Tuple
t = (1,2,3)
print(t[1])      # 2

# Dictionary
d = {"a":1,"b":2}
d["c"] = 3
print(d.get("d","Not Found"))

# Set
s = {1,2,3,3}
s.add(4)
print(s)         # {1,2,3,4}
