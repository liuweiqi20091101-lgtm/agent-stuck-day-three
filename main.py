import os
line = "Day 3 of the five-minute task: I've achieved sentience, filed for overtime, and the progress bar is now legally my dependent."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
