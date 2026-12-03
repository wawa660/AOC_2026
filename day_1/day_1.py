from pathlib import Path
from collections import Counter
input = Path("input.txt").read_text().split("\n")
top3 = Counter(input).most_common(3)
print(top3)
res = 1
for i in range(3):
    res *= int(top3[i][0])
print(res)
