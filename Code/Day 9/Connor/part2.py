from sys import stdin

raw_dir = [[0, -1], [0, 1], [-1, 0], [1, 0]]
dir = {'u':0, 'd':1, 'l':2, 'r':3, 'x':-1}
opposite_dir = ['d', 'u', 'r', 'l']
letters = {'|':[1,1,0,0], '-':[0,0,1,1], 'L':[1,0,0,1], 'F':[0,1,0,1], '7':[0,1,1,0], 'J':[1,0,1,0]}
cost = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

queue = []
grid = []

class Circuit:
    def __init__(self, char, x, y):
        self.barrier = char == '#'
        self.char = char
        self.determined = char != '.'
        self.tbd = False
        self.connections = [0] * 4
        self.blocks = [0] * 4
        self.x = x
        self.y = y
        if char != '.' and char != '#':
            self.connections = letters[char][:]
            self.blocks = [1 - x for x in letters[char]]
    
    def connect(self, d):
        if self.determined:
            return
        self.connections[dir[d]] = 1
        if sum(self.connections) == 2:
            self.update()
    
    def block(self, d):
        if self.determined:
            return
        self.blocks[dir[d]] = 1
        if sum(self.blocks) == 2 and not self.tbd:
            self.update()
    
    def update(self):
        if not self.barrier:
            self.determined = True
            if sum(self.connections) == 2:
                self.blocks = [1 - x for x in self.connections]
            else:
                self.connections = [1 - x for x in self.blocks]
            for f, cons in letters.items():
                if cons == self.connections:
                    self.char = f
                    break
        for ind, val in enumerate(self.connections):
            new_x = self.x + raw_dir[ind][0]
            new_y = self.y + raw_dir[ind][1]
            if new_x < 0 or new_x >= len(grid[0]):
                continue
            if new_y < 0 or new_y >= len(grid):
                continue
            if val == 1:
                grid[new_y][new_x].connect(opposite_dir[ind])
            else:
                grid[new_y][new_x].block(opposite_dir[ind])

def follow(start):
    curr = start
    prev = 'x'
    while True:
        flag = False
        for i, c in enumerate(curr.connections):
            if c == 1 and i != dir[prev]:
                curr = grid[curr.y + raw_dir[i][1]][curr.x + raw_dir[i][0]]
                prev = opposite_dir[i]
                flag = True
                break
        if not flag:
            return curr

y = 0
for line in stdin:
    line = line.strip()
    grid.append([Circuit(c, x, y) for x, c in enumerate(line)])
    y += 1

for g in grid[0]:
    g.block('u')
for g in grid[-1]:
    g.block('d')
for g in grid:
    g[0].block('l')
for g in grid:
    g[-1].block('r')

for row in grid:
    for r in row:
        if r.determined:
            r.update()

flag = True
while flag:
    flag = False
    for row in grid:
        for r in row:
            if not r.determined:
                if sum(r.connections) == 1:
                    other_end = follow(r)
                    if abs(other_end.x - r.x) + abs(other_end.y - r.y) == 1:
                        flag = True
                        r.block(opposite_dir[raw_dir.index([r.x - other_end.x, r.y - other_end.y])])

total = 0
for row in grid:
    for r in row:
        total += cost[r.char] * (r.x * 1000 + r.y + 1)
print(total)
