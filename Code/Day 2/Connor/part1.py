from sys import stdin

pattern = "roygbv"
key = dict((y, x) for (x,y) in enumerate(pattern))
repeat = len(pattern)
for line in stdin:
    line = line.strip()
    prev = 0
    length = 0
    for c in line:
        curr = key[c]
        length += (curr - prev - 1) % repeat + 1
        prev = curr
    print(length)