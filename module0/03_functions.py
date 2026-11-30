# 03_functions.py - run me with:  python3 03_functions.py
# A function is a named machine: inputs in, one output out.

def greet(name):            # def = define a machine called greet, input slot 'name'
    return f"Hello, {name}" # return = the value it hands back

print(greet("Zyd"))         # use it
print(greet("Budi"))        # use it again, no copy-paste

def add_tax(price, rate=0.11):   # second input has a default value
    return round(price * (1 + rate), 2)   # round() avoids 111.00000000000001

print(add_tax(100))         # uses default rate
print(add_tax(100, 0.2))    # overrides it

# Functions can call other functions
def is_valid_email(text):
    if "@" not in text:
        return False
    if text.count("@") != 1:
        return False
    after = text.split("@")[1]     # everything after the @
    return "." in after

print(is_valid_email("budi@example.com"))  # True
print(is_valid_email("budi.example.com"))  # False
print(is_valid_email("a@@b.com"))          # False
