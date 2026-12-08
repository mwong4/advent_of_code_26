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

distance_to_1 = min(distance_between('2026', '1'))
distance_to_2 = min(distance_between('2026', '2'))
distance_to_3 = min(distance_between('2026', '3'))

print(distance_to_1)
print(distance_to_2)
print(distance_to_3)

def create_peturbed_set(x, y, distance):
    result = set()
    for i in range(-distance, distance + 1):
        for j in range(-distance, distance + 1):
            if abs(i) + abs(j) == distance:
                result.add((x + i, y + j))
    return result

# Overlap is the middle
peturbed_set_1 = create_peturbed_set(47, 30, distance_to_1)
peturbed_set_2 = create_peturbed_set(29, 59, distance_to_2)
peturbed_set_3 = create_peturbed_set(56, 35, distance_to_3)

overlap = (peturbed_set_1 & peturbed_set_2 & peturbed_set_3)

print(overlap)

# candidates = []
# for i in range(length):
#     for j in range(length):
#         if abs(i - 47) + abs(j - 30) == distance_to_1 and abs(i - 29) + abs(j - 59) == distance_to_2 and abs(i - 56) + abs(j - 35) == distance_to_3:
#             candidates.append((i, j))

# print(candidates)