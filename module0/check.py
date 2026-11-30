# check.py - run me:  python check.py
# Tests your exercises.py. Read the FAIL hint, fix, run again.

import exercises

passed = 0
total = 0


def check(label, fn, hint):
    global passed, total
    total += 1
    try:
        ok = fn()
    except Exception as e:
        ok = False
        hint = f"crashed: {type(e).__name__}: {e}"
    if ok:
        passed += 1
        print(f"PASS  {label}")
    else:
        print(f"FAIL  {label}")
        print(f"      hint: {hint}")


def t1():
    c = exercises.city
    return isinstance(c, str) and c.strip() != "" and c != "None"


def t2():
    l = exercises.lead
    return (
        isinstance(l, dict)
        and set(l.keys()) == {"name", "email", "source"}
        and all(isinstance(v, str) and v.strip() for v in l.values())
    )


def t3():
    return exercises.double(4) == 8 and exercises.double(0) == 0 and exercises.double(-3) == -6


def t4():
    good = ["budi@example.com", "a.b@mail.co.id"]
    bad = ["budi.example.com", "a@@b.com", "a@b", "no-at-sign.com", ""]
    return all(exercises.is_valid_email(x) is True for x in good) and all(
        exercises.is_valid_email(x) is False for x in bad
    )


check("TODO 1  city is a non-empty text value", t1,
      'set city to text in quotes, e.g. city = "Jakarta"')

check("TODO 2  lead is a dict with name / email / source", t2,
      'shape: {"name": "...", "email": "...", "source": "..."}')

check("TODO 3  double(n) returns n * 2", t3,
      "inside the function write: return n * 2")

check("TODO 4  is_valid_email handles all 7 test cases", t4,
      "one '@' exactly, and a '.' after it -> look at 03_functions.py")

print()
print(f"{passed}/{total} passed")
if passed == total:
    print("Module 0 complete. Tell Alfred 'module 0 done' and ask for Module 1.")
else:
    print("Fix the FAILs above and run python check.py again.")
