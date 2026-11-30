# 01_hello.py - run me with:  python3 01_hello.py
# A program is instructions, top to bottom. Nothing else.

print("Hello, Zyd")          # print = show this on screen

name = "Zyd"                 # a box labeled 'name' holding text
age = 20                     # a box labeled 'age' holding a whole number (change it)
is_student = True            # a box labeled 'is_student' holding yes/no

print(name)
print(age)
print(is_student)

# You can put boxes inside other text with f"..." (f = format)
print(f"{name} is {age} years old.")

# Types matter. These two lines look similar but behave differently:
print("5" + "5")   # text + text = glued text -> 55
print(5 + 5)       # number + number = real addition -> 10

# A list is an ordered shelf, numbered from 0
skills = ["python", "n8n", "fastapi"]
print(skills[0])   # first item -> python
print(len(skills)) # how many items -> 3
