# python-foundations

Notes and exercises from learning Python from first principles, with no frameworks and no jargon, before moving on to backend services and automation work.

Everything here is plain Python 3 and runs with the standard library only.

## Layout

- `CURRICULUM.md` - the study plan this repo follows, from syntax to FastAPI and automation.
- `module0/` - the starting point: what a program is, variables, types, dicts, JSON, functions, files.
  - `00_START_HERE.md` - read this first, it explains the concepts in plain language.
  - `01_hello.py` to `04_files.py` - small runnable programs, each one concept.
  - `exercises.py` - the four exercises to solve.
  - `check.py` - a grader that runs your solutions and prints pass or fail per exercise.
- `python_basics/` - syntax and data structures, written as annotated reference code.
  - `module1_syntax.py` - expressions, control flow, functions.
  - `module2_data_structures.py` - list, dict, set, tuple, string, with the cost of each operation.
- `module1/` - the first service assignment, a webhook endpoint with validation. Spec only for now.

## Running it

```bash
python3 module0/01_hello.py
python3 module0/02_dicts.py
python3 module0/03_functions.py
python3 module0/04_files.py
```

Then solve `module0/exercises.py` and grade yourself:

```bash
cd module0 && python3 check.py
```

A fresh copy prints `0/4 passed` with a hint per exercise. That is the expected starting state, not a bug.

## Why it is written this way

The comments explain what the machine is doing, not just what the syntax means. A dict is a drawer with labeled slots. A function is a named machine, inputs in, one output out. That framing came before any framework, on purpose, because framework syntax is hard to read while the underlying data shapes are still fuzzy.


## Overview

Clean, structured implementation and documentation.
