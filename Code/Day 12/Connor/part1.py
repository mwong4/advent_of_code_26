from sys import stdin
from collections import defaultdict, deque

rooms = {}
raw_rooms = {}

raw_lines = ''.join([line for line in stdin]).strip()
blocks = list(map(lambda x: x.split("\n\n"), raw_lines.split("\n\n\n")))
for b in blocks:
    rooms[b[0][6]] = b[1].split('\n')
    raw_rooms[b[0][6]] = b[2].split('\n')

width = len(rooms['T'])

dir_chars = ['^', 'v', '<', '>']
directions = {'^':[0, -1], 'v':[0, 1], '<':[-1, 0], '>':[1, 0]}
entrance_func = {'^':lambda x: (x, width-1), 'v':lambda x: (x, 0), '<': lambda x: (width-1, x), '>':lambda x: (0, x)}

class Room:
    def __init__(self, moves, name):
        self.moves = moves
        self.name = name
    
    def from_recurse(self, layout, room_dictionary):
        for entr_dir in dir_chars:
            for entr_point in range(width):
                point = entrance_func[entr_dir](entr_point)
                sub_room = room_dictionary[layout[point[1]][point[0]]]
                for sub_entrance in sub_room.get_entrances(entr_dir):
                    stack = [((entr_dir, sub_entrance, point), 0)]
                    seen = {}
                    while stack:
                        info, curr_length = stack.pop()
                        for m in room_dictionary[layout[info[2][1]][info[2][0]]].get_moves(info[0], info[1]):
                            new_dir, new_entr, add_length = m
                            new_point = (info[2][0] + directions[new_dir][0], info[2][1] + directions[new_dir][1])
                            if (new_dir, new_entr, new_point) in seen and seen[(new_dir, new_entr, new_point)] <= curr_length + add_length:
                                continue
                            seen[(new_dir, new_entr, new_point)] = curr_length + add_length
                            if new_point[0] == -1:
                                if entr_dir != '>' or new_point[1] != entr_point or new_entr != sub_entrance:
                                    self.moves[entr_dir][entr_point + width * sub_entrance]['<'][new_point[1] + new_entr * width] = curr_length + add_length
                                continue
                            if new_point[1] == -1:
                                if entr_dir != 'v' or new_point[0] != entr_point or new_entr != sub_entrance:
                                    self.moves[entr_dir][entr_point + width * sub_entrance]['^'][new_point[0] + new_entr * width] = curr_length + add_length
                                continue
                            if new_point[0] == width:
                                if entr_dir != '<' or new_point[1] != entr_point or new_entr != sub_entrance:
                                    self.moves[entr_dir][entr_point + width * sub_entrance]['>'][new_point[1] + new_entr * width] = curr_length + add_length
                                continue
                            if new_point[1] == width:
                                if entr_dir != '^' or new_point[0] != entr_point or new_entr != sub_entrance:
                                    self.moves[entr_dir][entr_point + width * sub_entrance]['v'][new_point[0] + new_entr * width] = curr_length + add_length
                                continue
                            stack.append(((new_dir, new_entr, new_point), curr_length + add_length))

    
    def get_moves(self, dir, entrance):
        output = []
        if dir not in self.moves:
            return []
        if entrance not in self.moves[dir]:
            return []
        for d, sub_dict in self.moves[dir][entrance].items():
            for exit, length in sub_dict.items():
                output.append((d, exit, length))
        return output
    
    def get_entrances(self, dir):
        output = []
        if dir not in self.moves:
            return []
        return self.moves[dir].keys()

# fill raw rooms
base = {}
starts = [(width // 2, width - 1), (width // 2, 0), (width - 1, width // 2), (0, width // 2)]
for name, layout in raw_rooms.items():
    new_dict = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: -1))))
    for index, d in enumerate(dir_chars):
        queue = [(starts[index], 1)]
        seen = set([starts[index]])
        i = 0
        while i < len(queue):
            for _, change in directions.items():
                new_point = (queue[i][0][0] + change[0], queue[i][0][1] + change[1])
                if new_point in seen:
                    continue
                if new_point[0] == -1:
                    if d != '>':
                        new_dict[d][0]['<'][0] = queue[i][1]
                    continue
                if new_point[1] == -1:
                    if d != 'v':
                        new_dict[d][0]['^'][0] = queue[i][1]
                    continue
                if new_point[0] == width:
                    if d != '<':
                        new_dict[d][0]['>'][0] = queue[i][1]
                    continue
                if new_point[1] == width:
                    if d != '^':
                        new_dict[d][0]['v'][0] = queue[i][1]
                    continue
                if layout[new_point[1]][new_point[0]] == '#':
                    continue
                seen.add(new_point)
                queue.append([new_point, queue[i][1] + 1])
            i += 1
    base[name] = Room(new_dict, name)

# do the recursion
prev_level = base
for _ in range(8 + 1): # it's 9 for some reason and not 8
    next_level = {}
    for name, layout in rooms.items():
        r = Room(defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: -1)))), name)
        r.from_recurse(layout, prev_level)
        next_level[name] = r
    prev_level = next_level

print(min([min(map(lambda x: x[2], prev_level['T'].get_moves('>', i))) for i in prev_level['T'].get_entrances('>')]) - 1)
