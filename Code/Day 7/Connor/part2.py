from sys import stdin
from sympy import *

total = 0
name_indices = {}
instructions_base = []

for line in stdin:
    line = line.strip()
    pair = line.split(" is ")
    base = pair[0]
    if base not in name_indices:
        name_indices[base] = total
        total += 1
    instruction = pair[1]
    if "at" in instruction:
        point = list(map(int, instruction[3:].split(',')))
        instructions_base.append({base:1, "x":point[0], "y":point[1]})
    elif "from" in instruction:
        diffs = instruction.split(" from ")
        if diffs[1] not in name_indices:
            name_indices[diffs[1]] = total
            total += 1
        point = list(map(int, diffs[0].split(',')))
        instructions_base.append({base:1, diffs[1]:-1, "x":point[0], "y":point[1]})
    elif "between" in instruction:
        ends = instruction[8:].split(" and ")
        if ends[0] not in name_indices:
            name_indices[ends[0]] = total
            total += 1
        if ends[1] not in name_indices:
            name_indices[ends[1]] = total
            total += 1
        instructions_base.append({base:-2, ends[0]:1, ends[1]:1})
    else:
        print("BAD INPUT!! - input")
name_indices["x"] = total
name_indices["y"] = total + 1
total += 2

matrix = []
for inst in instructions_base:
    row = [0] * total
    for key, val in inst.items():
        row[name_indices[key]] = val
    matrix.append(row)
matrix = Matrix(matrix)
rref, pivots = matrix.rref()
print("{},{}".format(*rref.tolist()[pivots.index(name_indices["X"])][-2:]))
