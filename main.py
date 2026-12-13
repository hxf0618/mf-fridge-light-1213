import os

TEXT = "3 a.m.: half your sister's birthday cake, eaten standing—'it expires tomorrow,' you whisper; it doesn't. Breakfast blames the dog; I'll light his innocent face."

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
