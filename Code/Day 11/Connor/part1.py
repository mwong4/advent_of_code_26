from sys import stdin

commands = []
for line in stdin:
    line = line.strip()
    if "if" in line:
        line += " else acc"
    commands.append(line)

def apply(id, commands):
    acc = id
    for c in commands:
        ldict = {"acc": acc}
        exec(c, {}, ldict)
        acc = ldict["acc"]
    return acc

print(apply(2026, commands))
