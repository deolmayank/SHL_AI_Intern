import json

with open("catalog_fixed.json", encoding="utf-8") as f:
    data = json.load(f)

print(len(data))