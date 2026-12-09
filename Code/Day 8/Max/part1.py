from sys import stdin

# get inputs
seed = stdin.readline().split(': ')[1].strip()
pwd_start = int(stdin.readline().split(': ')[1])
pwd_len = int(stdin.readline().split(': ')[1])

# start generating
round_counter = 1
temp_str = seed
while(len(temp_str) < pwd_start + pwd_len):
    temp_str += "".join(reversed(temp_str[(round_counter - 1):((2 * round_counter) - 1)]))
    round_counter += 1

# print relevant section
print(temp_str[pwd_start - 1:pwd_start - 1 + pwd_len])