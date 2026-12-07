from sys import stdin
import math

adj_list = {}
count = 0

# First create adj graph
for line in stdin:
    first_split = line.strip().split('-')
    if first_split[0] not in adj_list:
        adj_list[first_split[0]] = []
    for number in first_split[1].split(','):
        if number not in adj_list:
            adj_list[number] = []
        adj_list[first_split[0]].append(number)
        adj_list[number].append(first_split[0])

# Find the distance from ID 2026 to ID 1, 2, 3
length = math.isqrt(len(adj_list))

def distance_between(start, target_id):
    visited = {start: True}
    queue = [(start, 0)]
    result  = set()

    while(queue):
        current, depth = queue.pop(0)

        if current == target_id:
            result.add(depth)

        for neighbor in adj_list[current]:
            if (neighbor not in visited):
                queue.append((neighbor, depth + 1))
                visited[neighbor] = True
    return result

distance_to_1 = min(distance_between(2026, 1))
distance_to_2 = min(distance_between(2026, 2))
distance_to_3 = min(distance_between(2026, 3))

# Overlap is the middle
overlap = (corner_0 & corner_1 & corner_2 & corner_3).pop()

print(overlap)