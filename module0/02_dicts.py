# 02_dicts.py - run me with:  python3 02_dicts.py
# A dict is a drawer with labeled slots. This is THE shape of backend data.

lead = {
    "name": "Budi",
    "email": "budi@example.com",
    "source": "whatsapp",
}

# Open one slot by its label
print(lead["name"])

# Add a new slot
lead["phone"] = "08123456789"
print(lead)

# Check whether a label exists before opening it (avoids a crash)
if "email" in lead:
    print("has email:", lead["email"])

# .get() is the safe way: returns None instead of crashing if the label is missing
print(lead.get("company"))        # None
print(lead.get("company", "unknown"))  # unknown

# ---- JSON: the same shape, as text ----
import json

as_text = json.dumps(lead, indent=2)   # dict -> text
print(as_text)
print(type(as_text))                   # <class 'str'>  (it is text now)

back_to_dict = json.loads(as_text)     # text -> dict
print(type(back_to_dict))              # <class 'dict'>
print(back_to_dict["name"])
