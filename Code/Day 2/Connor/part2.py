from sys import stdin

repeat = 6
for line in stdin:
    line = line.strip()
    # this cheese assumes the colour orange is present
    print(len(line) * repeat - (repeat - 1))

"""
# slightly less cheese
pattern = "roygbv"
repeat = len(pattern)
modified_pattern = pattern[1:] + pattern[:1]
for line in stdin:
    line = line.strip()
    extra = repeat - 1
    for i, c in enumerate(modified_pattern):
        if c in line:
            extra -= i
            break
    print(len(line) * repeat - extra)
#"""
