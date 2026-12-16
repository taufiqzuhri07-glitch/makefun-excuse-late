import os
os.makedirs("/output", exist_ok=True)
line = "Sorry I'm late — my cat sat on my keys and negotiated a five-minute hostage situation."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
