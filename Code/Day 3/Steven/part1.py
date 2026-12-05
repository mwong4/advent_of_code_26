#inputs are at ../_inputs
from sys import stdin
matrix = []
for line in stdin:
	matrix.append(list(line.strip()))

N, M = len(matrix), len(matrix[0])  # 141, 141
_set = set()

# (i,j), (i,j+k), (i+k, j), (i+k, j+k)
def is_square_hole(a,b,c,d):
	for (i,j) in [a,b,c,d]:
		if not (0 <= i < N) or not (0 <= j < N):
			return
	if not matrix[a[0]][a[1]] == '#':
		return
	if not matrix[b[0]][b[1]] == '#':
		return
	if not matrix[c[0]][c[1]] == '#':
		return
	if not matrix[d[0]][d[1]] == '#':
		return
	_point_set = tuple(sorted([a,b,c,d]))
	if _point_set not in _set:
		_set.add(tuple(_point_set))

for i in range(N):
	for j in range(M):
		if matrix[i][j] == '.':
			continue
		# Try to form a square
		for k in range(1,N):
			# Top left
			# (i,j), (i,j+k), (i+k, j), (i+k, j+k)
			is_square_hole((i,j), (i,j+k), (i+k, j), (i+k, j+k))
			# Top right
			is_square_hole((i,j), (i,j-k), (i+k, j), (i+k, j-k))
			# Bottom right
			is_square_hole((i,j), (i,j-k), (i-k, j), (i-k, j-k))
			# Bottom left
			is_square_hole((i,j), (i,j+k), (i-k, j), (i-k, j+k))

print(_set)
print(len(list(_set)))