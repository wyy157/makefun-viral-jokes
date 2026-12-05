import os

JOKE = "I asked an AI to take my job — it did, and now it charges me by the token just to ask it a question."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)

print(JOKE)
print(f"characters: {len(JOKE)}")
