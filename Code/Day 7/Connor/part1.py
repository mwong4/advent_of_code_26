from sys import stdin

raw_source = {}

for line in stdin:
    line = line.strip()
    pair = line.split(" is ")
    raw_source[pair[0]] = pair[1]

specifics = {}

def parse(input):
    if input in specifics:
        return specifics[input]
    
    instruction = raw_source[input]
    if "at" in instruction:
        specifics[input] = list(map(int, instruction[3:].split(',')))
        return specifics[input]
    if "from" in instruction:
        pair = instruction.split(" from ")
        specifics[input] = [x + y for x, y in zip(map(int, pair[0].split(',')), parse(pair[1]))]
        return specifics[input]
    if "between" in instruction:
        specifics[input] = [(x1 + x2)//2 for x1, x2 in zip(*map(parse, instruction[8:].split(" and ")))]
        return specifics[input]
    print("BAD INPUT!!")

point = parse("SHOVEL")
print("{},{}".format(*point))
