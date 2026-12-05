import math
from sys import stdin

def append_digit(number, added_digit):
    return (number * 10) + added_digit

def multiply(number, factor):
    return number * factor

def divide(number, divisor):
    return math.floor(number/divisor)

def swap(number, replacing, replace_with):
    copy = []
    for d in str(number):
        if d == str(replacing):
            copy.append(str(replace_with))
        else:
            copy.append(str(d))
    return int("".join(copy))


def octal(number):
    # deal w/ special case
    if not number:
        return 0

    digits = []
    while number:
        digits.insert(0, str(number % 8))
        number = math.floor(number / 8)

    return int("".join(digits))

def bksp(number):
    return math.floor(number/10)

def delegate(number, action):
    if action == '[9]':
        return append_digit(number, 9)
    elif action == '[bksp]':
        return bksp(number)
    elif action == '[*9]':
        return multiply(number, 9)
    elif action == '[/2]':
        return divide(number, 2)
    elif action == '[*5]':
        return multiply(number, 5)
    elif action == '[oct]':
        return octal(number)
    elif action == '[1->9]':
        return swap(number, 1, 9)
    elif action == '[0->2]':
        return swap(number, 0, 2)
    elif action == '[3]':
        return append_digit(number, 3)
    # Connor compatible input
    elif action == '[2]':
        return append_digit(number, 2)
    elif action == '[/3]':
        return divide(number, 3)
    elif action == '[*6]':
        return multiply(number, 6)
    elif action == '[0->7]':
        return swap(number, 0, 7)

# Doing this true recursively was too large, resorted to iterative recursion instead
def findOptions(actions, hash):
    stack = [0]
    LIMIT = 9999

    while stack:
        current_val = stack.pop()

        for i in range(len(actions)):
            copy = current_val
            copy = delegate(current_val, actions[i])

            if copy > LIMIT:
                copy = current_val
            
            if copy not in hash:
                hash[copy] = True
                stack.append(copy)


# main
actions = []
hash = {}

for line in stdin: # assuming runs once
    actions = line.split(' ')

## dfs, but iterative
findOptions(actions, hash)

# sum results in hash
print(sum(hash.keys()))