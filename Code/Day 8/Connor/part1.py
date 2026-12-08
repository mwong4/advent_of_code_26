seed = input().strip()[6:]
start = int(input().strip()[16:])
length = int(input().strip()[17:])

anticrypto = seed
n = 0
i = 0
while len(anticrypto) < start + length:
    anticrypto += anticrypto[2*n-i]
    i += 1
    if i > n:
        i = 0
        n += 1

print(anticrypto[start-1:(start+length-1)])
