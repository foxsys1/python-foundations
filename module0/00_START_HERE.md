# Module 0 - First Principles (no frameworks, no jargon)

Read this before touching any code. Nothing here needs installing.

## 1. What a computer actually does

A computer is a machine that follows instructions **exactly**, one at a time, in order,
and never guesses what you meant. If an instruction is wrong, it either does the wrong
thing or stops and complains. That complaint is called an **error**.

## 2. What a program is

A program is just a **text file** containing a list of instructions. That's all.

```
instruction 1
instruction 2
instruction 3
```

Python is one language for writing those instructions. Python reads your file from the
**top to the bottom** and executes each line before moving on.

## 3. A variable is a labeled box

When you write `name = "Zyd"` you are doing two things:

- creating a box
- writing a label on it

The box holds the value `"Zyd"`. Later, `print(name)` means "open the box labeled
`name` and show what's inside."

The `=` sign does **not** mean "equals" like in maths. It means **"put this in the box"**.

## 4. Values have types

The same box can hold different kinds of things, and Python cares which kind:

- `"Zyd"` - **text** (Python calls it `str`, short for string). Text always sits inside quotes.
- `19` - **whole number** (`int`)
- `19.5` - **decimal number** (`float`)
- `True` / `False` - **yes/no** (`bool`). No quotes, capital first letter.
- `["a", "b"]` - **list**: an ordered shelf of values, numbered from `0`.
- `{"name": "Zyd"}` - **dictionary** (`dict`): a drawer with labeled slots.

Why types matter: `"5" + "5"` gives `"55"` (text glued together), but `5 + 5` gives `10`.
A huge share of beginner bugs is just "I thought this was a number but it's text".

## 5. A dictionary is the single most important shape in backend work

```
lead = {
    "name": "Budi",
    "email": "budi@example.com",
    "source": "whatsapp",
}
```

Read it as: a drawer with three labeled slots. `lead["email"]` opens the slot labeled
`email`. This exact shape - labels paired with values - is how almost all data moves
between systems on the internet.

## 6. JSON is a dictionary written as text

When two programs talk over the internet they can't pass a Python box directly. They
send **text**. JSON is the agreed text format, and it looks almost identical to a Python
dict - just with double quotes everywhere:

```json
{"name": "Budi", "email": "budi@example.com", "source": "whatsapp"}
```

That's the whole idea. JSON = dict-shaped text. `json.dumps(...)` turns a dict into text;
`json.loads(...)` turns text back into a dict.

## 7. A function is a machine with a name

```
def double(n):
    return n * 2
```

- `def` = "I am defining a machine"
- `double` = the machine's name
- `(n)` = the input slot
- `return` = the output it hands back

You **define** it once, then **use** it as many times as you like: `double(4)` gives `8`.
Functions exist so you don't copy-paste the same five lines twenty times.

## 8. A file is memory that survives

Variables vanish when the program ends. A file stays on disk. So we save results to
files (often `.json`) and read them back next time.

## 9. What a webhook is (the payoff)

A **webhook** is a program that sits and waits for another program to send it a message
over the network. When the message arrives, the webhook runs some code and replies.

Concretely: WhatsApp gets a new message → WhatsApp's server sends a JSON message to your
program → your program reads `lead["name"]` out of it → it writes a row in a spreadsheet
→ it replies "ok".

Everything before this point in the module is what you need to do that last part.
Frameworks like FastAPI only handle the "sit and wait for a message" plumbing - the
actual thinking is dicts, functions, and files.

## 10. How to run your code

Open a terminal **in the folder containing the files** and type:

```
python3 01_hello.py
```

If it prints something, you ran a program. If it prints a red error, read the last line
first - that's usually the actual problem.

## Your exercise

Open `exercises.py`, fill in the four `TODO`s, then run:

```
python3 check.py
```

It will print PASS or FAIL for each one. When all four say PASS, you're done with
Module 0 and ready for real Python.
