# Brute forcing it cause I cant think of a smart way to do this
# I think there's a way to do this with memoize and dynamic programming but Im too dumb
from sys import stdin

table = [] # accessed as x, then y
tree_encounters = []

x = 0
for line in stdin:
    temp = []
    y = 0
    for char in line:
        temp.append(char)
        if char == '#':
            tree_encounters.append([x, y])
        y += 1
    table.append(temp)
    x += 1

square_count = 0
# Then parse through tree encounters
for t_e in tree_encounters:
    if table[t_e[1]][t_e[0]] == '#' and table[t_e[1]][t_e[1]] == '#':
        square_count += 1

print(square_count)