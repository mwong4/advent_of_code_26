import heapq # min heap
from sys import stdin
from collections import Counter
# min heap so neg
ids = [(v,k) for (k,v) in dict(Counter([int(x.strip()) for x in stdin])).items()]
heapq.heapify(ids)
res = 1 
for _ in range(3):
	res *= heapq.heappop(ids)[1]
print(res)