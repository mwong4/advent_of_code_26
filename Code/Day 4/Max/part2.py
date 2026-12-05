## Guiding principal
# Modifying part 1, I want to approach this recursively, by breaking the sting halfway

from sys import stdin
import math

def find_smallest_partition(left, length, line, parition_size):
    fail = True
    while (parition_size < length and fail):
        hash = {}
        fail = False
        i = left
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
    return parition_size

def find_smallest_partition_recur(left, length, line):
    # print(str(left) + "," + str(left + length) + " splits into " + str(left) + "," + str(left + length // 2) + " and " + str(left + (length // 2) + 1) + "," + str(left + (length // 2) + 1 + length - (length // 2)  - 1))
    if length <= 3000: # Kinda cheating here, assuming input is going to be large
        return 1000
    else:
        half_len = length // 2
        smallest_partition_left = find_smallest_partition_recur(left, half_len, line)
        smallest_partition_right = find_smallest_partition_recur(left + half_len + 1 , length - half_len  - 1, line)
        return find_smallest_partition(left, length, line, max(smallest_partition_left, smallest_partition_right))


full_str = ''

# First, combine string
for line in stdin:
    full_str += line.strip()

# call recur function
# print(find_smallest_partition_recur(0, len(full_str), full_str)) //what a waste of time
print(find_smallest_partition(0, len(full_str), full_str, 1))

