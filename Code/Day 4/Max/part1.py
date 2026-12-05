## Guiding principal
# The trick is we must find the minimal equal length partition of the
# string such that there is no overlap in known colors
# Ex: o??v???y
#     
#     o??v?
#     ??y

from sys import stdin

total = 0

for line in stdin:
    parition_size = 1
    fail = True
    while (parition_size < len(line) and fail):
        hash = {}
        fail = False
        i = 0
        # Check to see if partition works
        while(i < left + length - 1 and not fail):
            if (line[i] != '?'):
                key = i % parition_size

                if (key in hash) and (hash[key] != line[i]):
                    fail = True
                else:
                    hash[key] = line[i]
            i += 1

        if fail: # if fail, increase partition and try again
            parition_size += 1
    total += parition_size

print(total)