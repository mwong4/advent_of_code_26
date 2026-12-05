from collections import defaultdict
from sys import stdin

forest = []
trees = []
y = 0
for line in stdin:
    line = line.strip()
    forest.append(line)
    for x, c in enumerate(line):
        if c == '#':
            trees.append((x,y))
    y += 1
width = len(forest[0])

total = 0
for i in range(len(trees)):
    for j in range(i+1, len(trees)):
        # assumes trees[j][1] >= trees[i][1], which is true by construction
        if trees[i][1] - trees[j][1] >= trees[j][0] - trees[i][0] \
            or trees[j][0] - trees[i][0] > trees[j][1] - trees[i][1]:
            continue
        if (trees[i][0] + trees[i][1] + trees[j][0] + trees[j][1]) % 2 == 0:
            p1 = [(trees[i][0]+trees[j][0] + trees[j][1]-trees[i][1])//2, (trees[i][1]+trees[j][1] - trees[j][0]+trees[i][0])//2]
            p2 = [(trees[i][0]+trees[j][0] - trees[j][1]+trees[i][1])//2, (trees[i][1]+trees[j][1] + trees[j][0]-trees[i][0])//2]
            if p1[0] < 0 or p1[1] < 0 or p2[0] < 0 or p2[1] < 0:
                continue
            if p1[0] >= width or p1[1] >= y or p2[0] >= width or p2[1] >= y:
                continue
            if forest[p1[1]][p1[0]] == "#" and forest[p2[1]][p2[0]] == "#":
                total += 1

print(total)
