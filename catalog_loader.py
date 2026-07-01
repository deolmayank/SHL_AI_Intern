import json

def load_catalog():
    with open("catalog_fixed.json", "r", encoding="utf-8") as f:
        return json.load(f)