from bitarray import bitarray
from sys import stdin

grid = []
for line in stdin:
    grid.append(bitarray(map(lambda x: x == '#', line.strip())))

total = 0
for i in range(1, max(len(grid), len(grid[0]))):
    for j in range(len(grid) - i):
        f = grid[j] & grid[j+i]
        total += sum(f & (f >> i))
print(total)