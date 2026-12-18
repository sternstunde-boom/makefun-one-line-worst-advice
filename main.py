import os

LINE = "'Just wing it, confidence is content'—I winged my presentation and confidently explained the wrong slide deck to the wrong class."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
