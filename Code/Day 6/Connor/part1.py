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

for key, conns in connections.items():
    if len(conns) != 2:
        continue
    prev = key
    pair = list(conns)
    for _ in range(grid_size // 2):
        prev = list(connections[pair[0]] & connections[pair[1]] - set([prev]))[0]
        pair = list(connections[prev] - set(pair))
    print(prev)
    break
