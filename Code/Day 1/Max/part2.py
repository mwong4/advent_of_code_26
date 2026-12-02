# Run via `py part1.py < ../_inputs/input.txt`

from sys import stdin

hash = {}

for line in stdin:  # Can also be a list comp
    clean = line.strip()
    if clean in hash:
        hash[clean] += 1
    else: 
        hash[clean] = 1

sorted_hash = list(dict(sorted(hash.items(), key=lambda item: item[1]))) # Removed reverse from here

print(int(sorted_hash[0])*int(sorted_hash[1])*int(sorted_hash[2]))