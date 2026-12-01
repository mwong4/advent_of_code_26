import heapq # min heap
from sys import stdin
import math
from collections import Counter
ids = ([(-v,k) for (k,v) in dict(Counter([int(x.strip()) for x in stdin])).items()])
heapq.heapify(ids)
print(math.prod(heapq.heappop(ids)[1] for _ in range(3)))