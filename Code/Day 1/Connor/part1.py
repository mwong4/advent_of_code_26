import os

def find_max(hash):
    index = 0
    max = 0
    for i in range(len(hash)):
        if hash[i] > max:
            index = i
            max = hash[i]
    return index

hash = [0] * 1000 # none of the inputs are longer than 3 digits
for line in open(os.path.join(os.path.dirname(__file__), '..', '_inputs', 'input.txt')):
    hash[int(line.strip())] += 1

acc = 1
for _ in range(3):
    index = find_max(hash)
    acc *= index
    hash[index] = 0
print(acc)
