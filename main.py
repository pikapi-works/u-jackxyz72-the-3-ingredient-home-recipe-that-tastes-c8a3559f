"""Three-ingredient recipe entry.

Craft notes: the brief rewards appetite, specificity and cookability in
one line of at most 160 characters, so the line names exactly three cheap
ingredients first, then one cookable sequence (boil in skins, crush, fry
in foaming brown butter) and the lemon finish that cuts the richness.
Brown butter is the expensive-tasting trick; lacy edges give the reader a
texture to picture, and the closing contrast (steakhouse crust, pennies)
lands the value claim without spending characters on a list or preamble.
Deterministic: no network, no clock, no randomness.
"""
import os

# Craft pass: kept 'foaming' before brown butter because it signals the
# exact moment to add the crushed potatoes, making the method cookable.
ENTRY = (
    "Potatoes, butter, lemon: boil in skins, crush flat, fry in foaming "
    "brown butter till lacy, finish with lemon juice — steakhouse crust, pennies."
)

# Revision note: trimmed an earlier 171-character draft to 143 characters
# by cutting 'in their skins' to 'in skins' and dropping the flaky salt,
# which would have been a fourth ingredient and broken the brief.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
