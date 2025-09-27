# Python REPL & Module Commands — Notes

---

## 1. `pwd` (Not a Python command)

`pwd` = print working directory (Linux/Mac shell command).  

❌ Not valid in Python REPL.

✅ Python equivalent:

```python
import os
print(os.getcwd())
Output:

makefile
Copy code
C:\Users\bhask\OneDrive\Desktop\python\code\01_basic
Interview Tip:
Q: How do you get the current working directory in Python?
A: Use os.getcwd().

2. os Module
Provides functions to interact with the Operating System.

Example:

python
Copy code
import os
print(os.name)        # 'nt' on Windows, 'posix' on Linux/Mac
print(os.getcwd())    # Current working directory
3. sys Module
Gives access to system-specific parameters.

Example:

python
Copy code
import sys
print(sys.platform)   # 'win32' (Windows), 'linux', 'darwin' (Mac)
print(sys.version)    # Python version
Interview Tip:
Q: How do you detect the OS in Python?
A: Use sys.platform or os.name.

4. import module
Imports another Python file (.py) as a module.

Syntax:

python
Copy code
import module_name
❌ Wrong:

python
Copy code
import hello_world2.py  # File extension not allowed
✅ Correct:

python
Copy code
import hello_world2
Example (hello_world1.py):

python
Copy code
def fun(name):
    print(name)

name = "aman"
Usage:

python
Copy code
import hello_world1
hello_world1.fun("bhaskar")   # bhaskar
print(hello_world1.name)      # aman
5. from ... import ...
Import specific items from a module.

Example:

python
Copy code
from math import sqrt
print(sqrt(16))   # 4.0
6. reload(module)
Reloads a module without restarting Python REPL.

Useful when you edit the file and want to see changes.

Example:

python
Copy code
from importlib import reload
import hello_world1

reload(hello_world1)
⚠️ Common mistake:

python
Copy code
reaload  # ❌ Wrong
Correct spelling: reload

Interview Tip:
Q: When do you use reload()?
A: During development/testing in REPL, to re-import updated modules without restarting Python.

7. exit() / quit()
Exits Python REPL.

Equivalent to Ctrl+Z + Enter (Windows) or Ctrl+D (Linux/Mac).

python
Copy code
>>> exit()
8. KeyboardInterrupt
Triggered when you press Ctrl+C inside REPL.
Stops the current operation but does not exit REPL.

Example:

python
Copy code
while True:
    pass   # infinite loop
Press Ctrl+C → raises KeyboardInterrupt.

Interview Tip:
Q: How do you handle KeyboardInterrupt in Python?
A: Use try/except KeyboardInterrupt in long-running programs.

9. Clearing Screen
Inside REPL (Windows):

python
Copy code
import os
os.system("cls")
Linux/Mac:

python
Copy code
os.system("clear")
Example Session Flow
python
Copy code
>>> import os
>>> os.getcwd()
'C:\\Users\\bhask\\OneDrive\\Desktop\\python\\code\\01_basic'

>>> import hello_world1
>>> hello_world1.fun("bhaskar")
bhaskar

>>> hello_world1.name
'aman'

>>> from importlib import reload
>>> reload(hello_world1)
<module 'hello_world1' from 'C:\\...\\hello_world1.py'>
Interview Q&A Recap
Q1: What is the difference between import module and from module import?

import module → must prefix functions (module.func()).

from module import func → can call directly (func()).

Q2: Why can’t you use .py in import?

Because import works with module names, not filenames.

Q3: Why use reload()?

To reload a module after modifying its source, useful in REPL.

Q4: Difference between exit() and KeyboardInterrupt?

exit() quits REPL.

KeyboardInterrupt only stops current execution.

yaml
Copy code

---

If you want, I can also **add a visual diagram of REPL + import flow** inside this Markdown, so your notes look **super polished and interview-ready** in VS Code.  

Do you want me to do that?