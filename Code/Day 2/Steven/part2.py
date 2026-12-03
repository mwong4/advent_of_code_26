# r o y g b i v
from collections import Counter
# see helper.py
_map = {'rr':6,'ro':1,'ry':2,'rg':3,'rb':4,'rv':5,
'or':5,'oo':6,'oy':1,'og':2,'ob':3,'ov':4,
'yr':4,'yo':5,'yy':6,'yg':1,'yb':2,'yv':3,
'gr':3,'go':4,'gy':5,'gg':6,'gb':1,'gv':2,
'br':2,'bo':3,'by':4,'bg':5,'bb':6,'bv':1,
'vr':1,'vo':2,'vy':3,'vg':4,'vb':5,'vv':6}
letters = list(input())
pos = 'r'
res = [0]
def dank_search(pos, running_res, canditates):
	if canditates == {}:
		res[0] = max(running_res, res[0])
		return
	if pos in canditates:
		val = canditates[pos]
		canditates[pos] = 0
		del canditates[pos]
		dank_search(pos, running_res + (_map[pos + pos] * val), canditates)
		return
	for c in canditates:
		new_can = canditates.copy()
		new_can[c] -= 1
		if new_can[c] == 0:
			del new_can[c]
		dank_search(c, running_res + _map[pos + c], new_can)
	return
dank_search('r', 0, dict(Counter(letters)))
print(res[0])
