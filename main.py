"""Write the one-line late-excuse entry to /output/entry.txt.

The excuse: the keys were put somewhere "safe" this morning, and the
person who hid them — past me — has lawyered up and will not testify.
"""

import os

ENTRY = (
    "Sorry I'm late: I put my keys somewhere 'safe' this morning, "
    "and past me has lawyered up and won't testify."
)
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY.strip() == ENTRY
assert "\n" not in ENTRY
os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(ENTRY + "\n")
os.chmod(OUTPUT_PATH, 0o644)
print(ENTRY)
print(len(ENTRY))
