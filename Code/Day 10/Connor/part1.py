from sys import stdin

grid = []
robots = []
y = 0
for line in stdin:
    grid.append(line.strip())
    check = [(i, y) for i, c in enumerate(line) if c == '@']
    if check != []:
        robots.append(check)
    y += 1

def get(point):
    return grid[point[1]][point[0]]

dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]
def find_min(robot): #breadth first search w/ queue
    queue = [(robot, 0)]
    i = 0
    seen = set()
    while i < len(queue):
        seen.add(queue[i][0])
        # we can assume boundaries so all grid gets are safe
        for d in dirs:
            new_point = (queue[i][0][0] + d[0], queue[i][0][1] + d[1])
            if new_point in seen:
                continue
            if get(new_point) == '#':
                continue
            if get(new_point) == 'S':
                return queue[i][1] + 1
            if get(new_point) == '.':
                queue.append((new_point, queue[i][1] + 1))
                continue
            print("ERROR!!! invalid character")
        i += 1

acc = 1
for r in robots:
    acc *= sum(map(find_min, r))
print(acc)
