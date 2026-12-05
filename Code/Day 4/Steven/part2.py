from sys import stdin

def solve(s):
	if len(s) % 2 == 1:
		s += '?'
	for i in range(1, len(s)): # Skipping last loop to save pennies
		compressed = ['?'] * i
		j = 0
		flag = True
		for i in range(len(s)):
			if s[i] != '?' and compressed[j] == '?':
				compressed[j] = s[i]
			# Compressed must be chosen son
			if s[i] != '?' and s[i] != compressed[j]:
				flag = False
				break
			j += 1
			j = j % len(compressed)
		if flag:
			return len(compressed)
	return len(s)
#print(([solve(list(line.strip())) for line in stdin])) # Feels the aura
lines = ''
for line in stdin:
	lines += line.strip()
print(sum([solve(list(lines))])) # Feels the aura
## insanity.

	# a?v?y
	# avy
	# ayv 

	# 0 1 2 3 4 5 6 7
	# o??v???y
	# o?? XXX
 	# o??v XXX
	# o?yv?
	# o?yv?o?vy


	# ??bg?v??
	# b
	# bvbg