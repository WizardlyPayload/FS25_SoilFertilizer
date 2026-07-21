"""Scan all installed mod zips for keyboard bindings that could conflict.

Usage: python tools/find_keybind_conflicts.py [key substring, default 'KEY_h']
Prints every actionBinding whose default keyboard input contains the key.
"""
import os
import re
import sys
import zipfile

KEY = sys.argv[1] if len(sys.argv) > 1 else "KEY_h"
mods = os.path.expanduser(r"~\Documents\My Games\FarmingSimulator2025\mods")

pattern = re.compile(
    r'<actionBinding action="([^"]+)"\s*>.*?input="([^"]*)"', re.S
)

hits = []
for f in sorted(os.listdir(mods)):
    if not f.endswith(".zip"):
        continue
    try:
        with zipfile.ZipFile(os.path.join(mods, f)) as z:
            md = z.read("modDesc.xml").decode("utf-8", errors="replace")
    except Exception:
        continue
    for block in re.finditer(
        r'<actionBinding action="([^"]+)"[^/>]*>(.*?)</actionBinding>', md, re.S
    ):
        action, body = block.group(1), block.group(2)
        for b in re.finditer(r'input="([^"]*)"', body):
            inp = b.group(1)
            if KEY in inp.split() or KEY in inp:
                hits.append((f, action, inp))

for f, action, inp in hits:
    print(f"{f:55s} {action:35s} {inp}")
print("hits:", len(hits))
