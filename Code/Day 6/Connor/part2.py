from sys import stdin, exit
from collections import defaultdict
from math import sqrt

connections = defaultdict(set)
for line in stdin:
    parts = line.strip().split("-")
    base = int(parts[0])
    connection_list = list(map(int, parts[1].split(",")))
    for c in connection_list:
        connections[base].add(c)
        connections[c].add(base)

grid_size = int(sqrt(len(connections)))

connection_total = sum(map(len, connections.values()))

if connection_total != grid_size * (grid_size - 1) * 4:
    print("fails assumption")
    exit(1)

#find corner
corner = -1
for key, conns in connections.items():
    if len(conns) != 2:
        continue
    corner = key
    break

# build grid explicitly
positions = {}
seen = set([corner]) | connections[corner]
diagonal = list(connections[corner])
depth = 2
while len(diagonal) > 1:
    new_diagonal = []
    for i, (a, b) in enumerate(zip(diagonal, diagonal[1:])):
        new = list(connections[a] & connections[b] - seen)[0]
        new_diagonal.append(new)
        if depth <= grid_size:
            positions[new] = (depth - i - 1, i + 1)
        else:
            positions[new] = (grid_size - 1 - i, depth - grid_size + 1 + i)
        seen.add(new)
    if depth < grid_size:
        for i in list(connections[diagonal[-1]] - seen):
            new_diagonal.append(i)
            positions[i] = (0, depth)
            seen.add(i)
        for i in list(connections[diagonal[0]] - seen):
            new_diagonal.insert(0, i)
            positions[i] = (depth, 0)
            seen.add(i)
    diagonal = new_diagonal
    diagonal_set = set(diagonal)
    depth += 1

targets = [(), (47,30), (29, 59), (56, 35)]
position_x_diffs = [positions[2][0] - positions[1][0], positions[3][0] - positions[2][0]]
position_y_diffs = [positions[2][1] - positions[1][1], positions[3][1] - positions[2][1]]
target_x_diffs = [targets[2][0] - targets[1][0], targets[3][0] - targets[2][0]]
target_y_diffs = [targets[2][1] - targets[1][1], targets[3][1] - targets[2][1]]
transpose = False
if list(map(abs, position_x_diffs)) != list(map(abs, target_x_diffs)):
    transpose = True
    position_x_diffs, position_y_diffs = position_y_diffs, position_x_diffs
neg_x = position_x_diffs[0] // target_x_diffs[0]
neg_y = position_y_diffs[0] // target_y_diffs[0]

target_2026 = [0, 0]
if transpose:
    target_2026 = [targets[1][0] + neg_y * (positions[2026][1] - positions[1][1]), \
                    targets[1][1] + neg_x * (positions[2026][0] - positions[1][0])]
else:
    target_2026 = [targets[1][0] + neg_x * (positions[2026][0] - positions[1][0]), \
                    targets[1][1] + neg_y * (positions[2026][1] - positions[1][1])]
print(",".join(map(str, target_2026)))
