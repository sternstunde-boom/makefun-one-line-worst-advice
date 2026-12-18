import os

LINE = "'Never go to bed angry,' they said—we stayed up till 4 a.m. inventing six new things to fight about."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
