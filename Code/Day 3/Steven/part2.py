
from sys import stdin
matrix = [list(line.strip()) for line in stdin]
N, M = len(matrix), len(matrix[0])
_set = set()
points = []
for i in range(N):
    for j in range(M):
        if matrix[i][j] == '#':
            points.append((i, j))


def globglob(p1, p2, p3, p4):
    for r, c in (p3, p4):
        if not (0 <= r < N and 0 <= c < N):
            return
        if matrix[r][c] != '#':
            return
    point_set = tuple(sorted((p1, p2, p3, p4)))
    _set.add(point_set)


for i in range(len(points)):
    for j in range(i + 1, len(points)):
        p1, p2 = points[i], points[j]
        dr = p1[0] - p2[0]
        dc = p1[1] - p2[1]
        p3 = (p1[0] - dc, p1[1] + dr)
        p4 = (p2[0] - dc, p2[1] + dr)
        globglob(p1, p2, p3, p4)
        p5 = (p1[0] + dc, p1[1] - dr)
        p6 = (p2[0] + dc, p2[1] - dr)
        globglob(p1, p2, p5, p6)


print(len(_set))
