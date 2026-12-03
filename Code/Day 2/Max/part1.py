import sys

mapping = {
'r': 0,
'o': 1,
'y': 2,
'g': 3,
'b': 4,
'v': 5
}
prev = 'r'
total = 0

while char := sys.stdin.read(1):
    if mapping[char] <= mapping[prev]:
        total += (5 - mapping[prev]) + (mapping[char]) + 1
    else: 
        total += mapping[char] - mapping[prev]
    prev = char

print("total: " + str(total))