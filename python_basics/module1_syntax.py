"""
================================================================================
MODULE 1 (DEEP DIVE): PYTHON FUNDAMENTALS, MEMORY MODEL & CPYTHON INTERNALS
================================================================================
This is an exhaustive, first-principles guide. Read every comment as if you are 
studying for a senior systems architecture interview. No hand-waving.
================================================================================
"""

# ==============================================================================
# 1. THE CPYTHON MEMORY MODEL: NAMES, OBJECTS, AND REFERENCES
# ==============================================================================
"""
DEEP DIVE THEORY:
In CPython (the standard reference implementation of Python written in C), 
EVERYTHING is an object. An integer like `42` is not just a raw binary number 
stored in a CPU register; it is a full C struct (called `PyObject`) allocated on 
the heap.

That struct contains:
  1. `ob_refcnt`: A reference counter tracking how many variables point to this object.
  2. `ob_type`: A pointer to the type object (telling Python it is an int).
  3. The actual value (e.g., 42).

WHEN YOU WRITE:
    x = 42
    y = x
- Python allocates a `PyObject` on the heap for `42`.
- `x` becomes a label (pointer) pointing to that memory address.
- `y` becomes another label pointing to the EXACT SAME memory address.
- The reference count (`ob_refcnt`) of `42` becomes 2.

MUTABLE vs IMMUTABLE:
- IMMUTABLE (int, float, str, tuple): Once created, the value in RAM CANNOT change.
  If you do `x = x + 1`, Python allocates a NEW object (`43`) on the heap, and 
  points `x` to it. The old object `42` has its reference count decreased by 1.
- MUTABLE (list, dict, set): The object in RAM CAN be modified in place without 
  changing its memory address.
"""

# Demonstration of memory identities (id() returns the actual RAM memory address)
a = 1000
b = 1000
print(f"Value: {a}, Address of a: {id(a)}, Address of b: {id(b)}")
# Note: For large ints, they might have different IDs because they are distinct heap objects.
# But for small integers (-5 to 256), CPython pre-allocates them (integer interning).

# Mutability Demonstration
my_list = [1, 2, 3]
print(f"Original list ID: {id(my_list)}")
my_list.append(4)  # Modified IN PLACE
print(f"Modified list ID: {id(my_list)}") # SAME ID! The object itself changed in RAM.


# ==============================================================================
# 2. CONTROL FLOW & THE BYTECODE MACHINE
# ==============================================================================
"""
DEEP DIVE THEORY:
Python is an interpreted/bytecode-compiled language. When you run a script, 
CPython compiles your `.py` code into bytecode instructions, which are then 
executed by a stack-based virtual machine (the evaluation loop in C).

- `if/elif/else`: Evaluates conditional boolean expressions. Under the hood, 
  it evaluates the truthiness (`__bool__` or `__len__` method of the object) and 
  performs conditional jumps (JUMP_IF_FALSE) in bytecode.
- Loops (`for`): Calls `iter()` on the collection to get an iterator object, 
  then repeatedly calls `next()` until a `StopIteration` exception is raised.
"""

# Example: Truthiness evaluation under the hood
# In Python, empty collections ([], {}, \"\"), 0, 0.0, and None evaluate to False.
items = []
if not items:  # Evaluates via __len__() == 0
    print("Collection is empty (evaluated as False)")


# ==============================================================================
# 3. FUNCTIONS, STACK FRAMES, AND NAMESPACES
# ==============================================================================
"""
DEEP DIVE THEORY:
Every time a function is called, CPython pushes a new **Stack Frame** onto the 
call stack. 
- Local variables live inside that frame's local namespace.
- When the function returns, its stack frame is popped off, and local variables 
  are destroyed (unless referenced elsewhere via closures/references).

PASS-BY-OBJECT-REFERENCE:
Python is strictly **pass-by-object-reference** (often incorrectly called pass-by-value 
or pass-by-reference). 
- You pass references to objects into functions. 
- If you mutate a mutable object inside a function (e.g., `lst.append()`), the 
  caller sees the change. 
- If you rebind the parameter name (e.g., `lst = [99]`), you only change the 
  local variable pointer inside the function frame; the caller remains untouched.
"""

def modify_list_in_place(target_list: list):
    target_list.append(99)  # Mutates the heap object seen by caller

def rebind_local_reference(target_list: list):
    target_list = [99, 100] # Rebinds local pointer only; caller unaffected

test_lst = [1, 2]
modify_list_in_place(test_lst)
print("After modify_in_place:", test_lst)  # [1, 2, 99]

rebind_local_reference(test_lst)
print("After rebind_reference:", test_lst) # Still [1, 2, 99]!


# ==============================================================================
# 4. COMPREHENSIVE EXERCISES & SOLUTIONS GUIDE
# ==============================================================================

def exercise_1_even_or_odd(number: int) -> str:
    """
    DETAILED SOLUTION GUIDE:
    The modulo operator `%` calculates the remainder of division.
    `number % 2 == 0` checks if there is no remainder when divided by 2.
    Time Complexity: O(1)
    Space Complexity: O(1)
    """
    if number % 2 == 0:
        return "Even"
    return "Odd"


def exercise_2_reverse_string(text: str) -> str:
    """
    DETAILED SOLUTION GUIDE:
    Strings are immutable in Python, so we cannot modify them in place.
    Method A (Pythonic): `text[::-1]` (uses C-level slicing).
    Method B (Algorithmic): Convert to list of chars, swap pointers from ends, join.
    """
    # Algorithmic two-pointer reversal approach:
    chars = list(text)
    left = 0
    right = len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)


if __name__ == "__main__":
    print("Testing Module 1 Solutions...")
    assert exercise_1_even_or_odd(4) == "Even"
    assert exercise_1_even_or_odd(7) == "Odd"
    assert exercise_2_reverse_string("hello") == "olleh"
    assert exercise_2_reverse_string("backend") == "dneckab"
    print("All Module 1 tests passed successfully!")
