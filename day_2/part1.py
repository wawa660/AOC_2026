from pathlib import Path
prog = Path("input.txt").read_text()
#prog = "vbgyor"
enc = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
curr_pos = 0
dist = 0
for i in prog:
    i = enc[i]
    if curr_pos < i:
        dist += i - curr_pos
    elif curr_pos > i:
        dist += 6 - curr_pos + i #subtract from 6 to loop back (mod arith)
    else: 
        dist += 6
    curr_pos = i
        
print(dist)