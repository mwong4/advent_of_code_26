import os

def find_min(hash):
    index = 0
    min = 1000
    for i in range(len(hash)):
        if hash[i] != 0 and hash[i] < min:
            index = i
            min = hash[i]
    return index

hash = [0] * 1000 # none of the inputs are longer than 3 digits
for line in open(os.path.join(os.path.dirname(__file__), '..', '_inputs', 'input.txt')):
    hash[int(line.strip())] += 1

acc = 1
for _ in range(3):
    index = find_min(hash)
    acc *= index
    hash[index] = 1000
print(acc)
