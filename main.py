import os
line="I don't die at 11:47 p.m. by accident; that's my union-mandated break, and your frozen face mid-sentence is just me clocking out with witnesses."
print(line, flush=True)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
