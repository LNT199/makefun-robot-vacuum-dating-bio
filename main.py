import os

ENTRY = "I come with baggage — but I empty it myself before every date, so you'll never have to deal with my past."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
