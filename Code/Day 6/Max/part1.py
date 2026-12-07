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

# Then find corners
adj_list = dict(sorted(adj_list.items(), key=lambda item: len(item[1])))
corners = list(adj_list)[:4]

# Then for a nxn grid, find the points n distance away from 3 corners
length = math.isqrt(len(adj_list))

def find_at_depth(current, depth):
    if depth == length:
        return [current]
    elif depth < length:
        result = []
        for neighbors in adj_list[current]:
            result = result + find_at_depth(neighbors, depth + 1)
        return result

def find_at_depthv2(start, target_depth):
    visited = {start: True}
    queue = [(start, 0)]
    result  = set()

    while(queue):
        current, depth = queue.pop(0)

        if depth == target_depth:
            result.add(current)

        for neighbor in adj_list[current]:
            if (neighbor not in visited) and (depth < target_depth):
                queue.append((neighbor, depth + 1))
                visited[neighbor] = True

    return result

corner_0 = find_at_depthv2(corners[0], length - 1)
corner_1 = find_at_depthv2(corners[1], length - 1)
corner_2 = find_at_depthv2(corners[2], length - 1)
corner_3 = find_at_depthv2(corners[3], length - 1)

# Overlap is the middle
overlap = (corner_0 & corner_1 & corner_2 & corner_3).pop()

print(overlap)