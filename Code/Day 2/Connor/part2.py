from sys import stdin

repeat = 6
for line in stdin:
    line = line.strip()
    # this cheese assumes all colours are present
    print(len(line) * repeat - (repeat - 1))