"""
================================================================================
MODULE 2: DATA STRUCTURES FROM FIRST PRINCIPLES
================================================================================
Why this matters: Every backend system and every LeetCode problem is built on
these structures. If you understand WHAT they are made of and WHY operations
cost what they cost, you stop memorising and start deriving.
================================================================================
"""

# ==============================================================================
# 1. THE LIST (Dynamic Array) - THE WORKHORSE
# ==============================================================================
"""
WHAT IT ACTUALLY IS:
A list in Python is a dynamic array. Under the hood it is ONE contiguous block
of memory holding POINTERS to objects. When it fills up, Python allocates a
bigger block (roughly 1.125x growth) and copies the pointers over.

WHY THIS SHAPES PERFORMANCE:
- `append(x)`         -> O(1) amortised. Just write the pointer at the end
                         (occasionally O(n) when it must resize & copy).
- `arr[i]`            -> O(1). It is pure pointer arithmetic:
                         address = start_of_block + i * 8 bytes.
- `arr[a:b]` (slice)  -> O(k) where k = slice length (it copies pointers).
- `x in arr`          -> O(n). It must walk each element (no way to jump).
- `arr.insert(0, x)`  -> O(n). Every element after index 0 must shift right.
- `arr.pop()`         -> O(1) (removes from the end).
- `arr.pop(0)`        -> O(n) (all elements shift left).

BACKEND IMPLICATION:
Never do `queue.pop(0)` in a hot loop. Use `collections.deque` for that.
"""

from collections import deque
import time

# Benchmark proof: pop(0) vs deque.popleft()
N = 100_000
lst = list(range(N))
dq = deque(range(N))

t0 = time.perf_counter()
for _ in range(N):
    lst.pop(0)          # O(n) each -> O(n^2) total
t_list = time.perf_counter() - t0

t0 = time.perf_counter()
for _ in range(N):
    dq.popleft()        # O(1) each -> O(n) total
t_deque = time.perf_counter() - t0

print(f"list.pop(0) x{N}: {t_list:.4f}s")
print(f"deque.popleft() x{N}: {t_deque:.4f}s")
print(f"Speedup: {t_list / t_deque:.0f}x")


# ==============================================================================
# 2. THE DICT (Hash Map) - THE MOST IMPORTANT STRUCTURE IN BACKEND ENGINEERING
# ==============================================================================
"""
WHAT IT ACTUALLY IS:
A dict is an open-addressing hash table: a flat array of "slots". Each slot is
either EMPTY or holds (hash, key, value). Three steps happen on every operation:

  1. HASH:     h = hash(key)            e.g. hash("yazid") -> some 64-bit int
  2. INDEX:    i = h % table_size       e.g. -> slot 37
  3. PROBE:    if slot 37 is occupied by a DIFFERENT key, Python probes the
               next slots (perturbation sequence) until it finds the key or an
               empty slot.

WHY LOOKUP IS O(1) *AVERAGE* BUT O(n) *WORST CASE*:
- Average: the hash spreads keys evenly, so almost always you hit the key in
  slot i within a couple of probes.
- Worst case: EVERY key collides into the same slot (a pathological hash or an
  attacker choosing keys). Then every lookup scans the whole probe chain.
- Python's real cost: 1/3 of the hash is used for index, 2/3 for perturbation,
  which prevents clustering. This is Design and Analysis of Algorithms
  (CLRS chapter 11) in production code.

MUTABILITY RULE (very common interview trap):
Keys must be HASHABLE = immutable. Strings, ints, tuples of immutables: yes.
Lists, dicts, sets: NO (their hash would change when mutated).
"""

# Core operations and their true costs
user = {"id": 1, "name": "Yazid", "skills": ["Python", "Go"]}

user["email"] = "a@b.com"        # insert/update -> O(1) avg
email = user.get("email")        # lookup       -> O(1) avg, None if missing
user.get("phone", "n/a")         # safe lookup with default -> O(1)
del user["id"]                   # delete       -> O(1) avg

for key, value in user.items():  # iteration    -> O(n) total
    print(key, "=", value)

# Counting pattern -> this is THE most used dict pattern in interviews
def char_frequency(text: str) -> dict:
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

print(char_frequency("mississippi"))


# ==============================================================================
# 3. SETS - HASH MAP WITH NO VALUES
# ==============================================================================
"""
A set is the same hash table but only stores keys. 
- Membership test `x in s` -> O(1) avg  (vs O(n) for a list)
- Removes duplicates automatically.
- Cannot be keyed by, or contain, mutable objects.

USE CASE: "has this ID been processed already?" in a scraper / crawler loop.
That is exactly how we prevent infinite crawling loops in the eLOK crawler.
"""
seen = set()
for url in ["a", "b", "a", "c"]:
    if url in seen:          # O(1)
        print(f"skip duplicate: {url}")
        continue
    seen.add(url)
print(seen)


# ==============================================================================
# 4. TUPLES - IMMUTABLE, HASHABLE, AND SLIGHTLY CHEAPER
# ==============================================================================
"""
A tuple is a fixed-size contiguous array of pointers. Because it cannot change,
Python can hash it => use it as a dict key. Perfect for compound keys.
"""
grid = {}
grid[(0, 0)] = "start"        # tuple as key -> legal
grid[(3, 4)] = "end"
print(grid)

# Trick that appears in DFS/BFS LeetCode problems constantly:
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]


# ==============================================================================
# 5. STRINGS - IMMUTABLE SEQUENCES
# ==============================================================================
"""
Python strings are immutable. `s += x` inside a loop creates a NEW string and
copies everything => O(n^2) over the loop. Use a list + "".join(parts) -> O(n).
"""
parts = []
for i in range(1000):
    parts.append(str(i))
result = "".join(parts)       # O(n) total. The correct pattern.
print(len(result))


# ==============================================================================
# ASSIGNMENTS (do these after reading; run this file to check)
# ==============================================================================

def a1_dedupe_keep_order(items: list) -> list:
    """
    Return a list with duplicates removed, preserving first-seen order.
    Constraint: must be O(n) overall -> you must use a set for membership.
    """
    pass


def a2_group_by_first_letter(words: list) -> dict:
    """
    {'apple','avocado','banana'} -> {'a': ['apple','avocado'], 'b': ['banana']}
    Uses setdefault or defaultdict-style grouping.
    """
    pass


def a3_most_common_word(text: str) -> str:
    """
    Return the most frequent word (lowercased, split on whitespace).
    Tie -> return the one that appeared first.
    """
    pass


if __name__ == "__main__":
    print("Run your own asserts here, e.g.:")
    print("assert a1_dedupe_keep_order([1,2,1,3,2]) == [1,2,3]")
