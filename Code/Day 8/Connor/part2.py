from math import sqrt, floor
seed = input().strip()[6:]
start = int(input().strip()[16:]) + 100000000000000
length = int(input().strip()[17:])

def triangle(n):
    return n * (n+1) // 2

def untriangle(n):
    test = floor(sqrt(2 * n))
    if triangle(test) >= n:
        return test
    return test + 1

rev = False
undo = start - len(seed)
i = 1
while untriangle(undo) == untriangle(undo + length - 1):
    rev = rev == False
    undo = 2 * untriangle(undo) - (undo - triangle(untriangle(undo)-1)) - length - len(seed) + 1
    i += 1

undo += len(seed)

anticrypto = seed
n = 0
i = 0
while len(anticrypto) < undo + length:
    anticrypto += anticrypto[2*n-i]
    i += 1
    if i > n:
        i = 0
        n += 1
if rev:
    print("".join(reversed(anticrypto[undo-1:(undo+length-1)])))
else:
    print(anticrypto[undo-1:(undo+length-1)])
