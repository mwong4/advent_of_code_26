import sys

soln = ''
hash = {
    'r': 0, 
    'o': 0, 
    'y': 0, 
    'g': 0, 
    'b': 0, 
    'v': 0
}

# First prepare hash
while char := sys.stdin.read(1):
    hash[str(char)] += 1

# Then use shrinking window, starting at r but going right
## So starting at the r in roygbv, then going to v, then b, then g, etc
letters = ['r', 'v', 'b', 'g', 'y', 'o']
i = 0

while (i < 6):
    soln += letters[i] * hash[letters[i]]
    i += 1

print(soln)