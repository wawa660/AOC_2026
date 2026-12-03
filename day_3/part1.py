from pathlib import Path

forest_map = Path("input.txt").read_text().split('\n')
n = 141
squares = 0

for r in range(n):
    for c in range(n):
        if forest_map[r][c] == '#':
            for i in range(c + 1, n):
                if forest_map[r][i] == '#' and (r + i - c) < n:
                    if forest_map[r + i - c][i] == '#' and forest_map[r + i - c][c] == '#':
                        squares += 1
                    
print(squares)