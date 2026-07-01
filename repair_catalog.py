import re

with open("catalog.json", "r", encoding="utf-8") as f:
    text = f.read()

# Join broken strings like:
# "Microsoft
# 365 (New)"
text = re.sub(
    r'"([^"\n]*)\n([^"\n]*)"',
    lambda m: '"' + m.group(1) + " " + m.group(2) + '"',
    text,
)

with open("catalog_fixed.json", "w", encoding="utf-8") as f:
    f.write(text)

print("Repair completed.")