from collections import defaultdict
from sys import stdin

trees = []
y = 0
for line in stdin:
    for x, c in enumerate(line):
        if c == '#':
            trees.append((x,y))
    y += 1

mids = defaultdict(list)
for i in range(len(trees)):
    for j in range(i+1, len(trees)):
        if (trees[i][0] + trees[i][1] + trees[j][0] + trees[j][1]) % 2 == 0:
            mids[((trees[i][0] + trees[j][0]) / 2, (trees[i][1] + trees[j][1]) / 2)].append((trees[i][0]-trees[j][0], trees[i][1] - trees[j][1]))

total = 0
for _, l in mids.items():
    if len(l) <= 1:
        continue
    for a in range(len(l)):
        for b in range(a+1, len(l)):
            if abs(l[a][0]) == abs(l[b][1]) and abs(l[a][1]) == abs(l[b][0]):
                if l[a][0] * l[b][0] == -l[a][1] * l[b][1]:
                    total += 1
print(total)
