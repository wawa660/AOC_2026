from pathlib import Path
from collections import Counter
input = Path("input.txt").read_text().split("\n")
bot3 = Counter(input).most_common()[-3:]
print(bot3)
res = 1
for i in range(3):
    res *= int(bot3[i][0])
print(res)