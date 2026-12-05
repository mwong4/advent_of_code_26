from sys import stdin

def backspace():
    return lambda i: i // 10

def div(v):
    return lambda x: x // v

def mul(v):
    return lambda x: x * v

def app(v):
    return lambda x: 10 * x + v

def octal():
    return lambda x: int(oct(x)[2:])

def repl(a, b):
    return lambda x: int(str(x).replace(str(a), str(b)))

MAXIMUM = 10000

raw_commands = list(map(lambda x: x[1:-1],input().strip().split()))

full_commands = []

for c in raw_commands:
    if c == "oct":
        full_commands.append(octal())
        continue
    if c == "bksp":
        full_commands.append(backspace())
        continue
    if '->' in c:
        parts = c.split('->')
        full_commands.append(repl(parts[0], parts[1]))
        continue
    if '/' in c:
        full_commands.append(div(int(c[1:])))
        continue
    if '*' in c:
        full_commands.append(mul(int(c[1:])))
        continue
    full_commands.append(app(int(c)))

vals = set()
queue = [0]
i = 0
while i < len(queue):
    for f in full_commands:
        output = (f)(queue[i])
        if output in vals:
            continue
        if output >= 10000:
            continue
        vals.add(output)
        queue.append(output)
    i += 1
print(sum(vals))
