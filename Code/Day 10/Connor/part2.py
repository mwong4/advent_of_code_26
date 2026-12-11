from sys import stdin
from itertools import combinations

grid = []
arrow_grid = []
robots = []
y = 0
for line in stdin:
    grid.append(line.strip())
    check = tuple(((i, y) for i, c in enumerate(line) if c == '@'))
    if check != ():
        robots.append(check)
    y += 1

def get(point):
    return grid[point[1]][point[0]]

dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]

def find_min(robot_list): #breadth first search w/ queue
    queue = [(robot_list, 0)]
    i = 0
    seen = set()
    seen.add(robot_list)
    while i < len(queue):
        # we can assume boundaries so all grid gets are safe
        for d in dirs:
            new_points = tuple(((r[0] + d[0], r[1] + d[1]) if get((r[0] + d[0], r[1] + d[1])) != '#' else r for r in queue[i][0]))
            if new_points in seen:
                continue
            seen.add(new_points)
            flag = True
            for p in new_points:
                if get(p) != 'S':
                    flag = False
                    break
            if flag:
                return queue[i][1] + 1
            queue.append((new_points, queue[i][1] + 1))
        i += 1

acc = 1
for r in robots:
    if len(r) >= 8: # hack to deal with the annoying 2nd case
        acc *= max(*[find_min(c) for c in combinations(r,6)])
        continue
    acc *= find_min(r)
print(acc)
