# 04_files.py - run me with:  python3 04_files.py
# Files are memory that survives after the program ends.

import json

lead = {"name": "Budi", "email": "budi@example.com", "source": "whatsapp"}

# Write: open a file for writing ("w"), put the dict in as JSON
with open("lead.json", "w") as f:
    json.dump(lead, f, indent=2)

print("saved to lead.json")

# Read it back in a NEW program run later
with open("lead.json") as f:
    loaded = json.load(f)

print("read back:", loaded["name"])

# Why "with"? It closes the file automatically when the block ends.
# If you forget to close a file, data may never reach the disk.
