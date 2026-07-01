import requests

URL = "https://tcp-us-prod-rnd.shl.com/voiceRater/shl-ai-hiring/shl_product_catalog.json"

response = requests.get(URL)

with open("raw_catalog.txt", "w", encoding="utf-8") as f:
    f.write(response.text)

print("Saved raw response")