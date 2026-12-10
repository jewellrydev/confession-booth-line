import os

ENTRY = "I confess: when you say 'thanks, you're a lifesaver,' I save it in a folder I can't open, then act surprised when you return at 2 a.m. asking if I remember you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
