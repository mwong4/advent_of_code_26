from sys import stdin
import math

# :(
# Reddit and ChatGPT had to help me through understanding this

# get inputs
seed = stdin.readline().split(': ')[1].strip()
pwd_start = int(stdin.readline().split(': ')[1]) + 100000000000000
pwd_len = int(stdin.readline().split(': ')[1])

soln = ''

position = pwd_start
for i in range(pwd_len):
    position = pwd_start + i

    # first figure out number of steps required
    steps = (-1 + math.isqrt(1 + (8 * position) - (8 * len(seed))))//2

    if len(seed) + steps * (steps + 1) // 2 < position:
        steps += 1
    
    while steps > 0:
        # decide if in newly appended section
        # let P = position, N be the step, and L_N be the length of the string at N'th step
        # P <= L_N is implied, so if P occupies the region between L_N-1 and L_N, ie P > L_N-1
            # Then it is in the newly appended region
        if position > len(seed) + ((steps * (steps - 1))//2): 
            # If yes, determine offset, then reverse
            # let P = position, N be the step, and L_N be the length of the string at N'th step, S be the length of the seed
            # removing L_N-1 gets you into before L_N-1, therefore offset = P - L_N-1 - 1
            # and reversing is N - 1 - offset
            # sine you started at position N
            # therefore new position is N + (N - 1 - (P - L_N-1 - 1))
            #                         = ...
            #                         = (2N - L_N-1 - P)

            position = 2 * steps + len(seed) + ((steps * (steps - 1))//2) - position
        steps -= 1
            
    soln += (seed[position - 1])

print(soln)