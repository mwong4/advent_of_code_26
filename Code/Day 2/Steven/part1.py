# r o y g b i v
from sys import stdin
res = 0
# see helper.py
_map = {'rr':6,'ro':1,'ry':2,'rg':3,'rb':4,'rv':5,
'or':5,'oo':6,'oy':1,'og':2,'ob':3,'ov':4,
'yr':4,'yo':5,'yy':6,'yg':1,'yb':2,'yv':3,
'gr':3,'go':4,'gy':5,'gg':6,'gb':1,'gv':2,
'br':2,'bo':3,'by':4,'bg':5,'bb':6,'bv':1,
'vr':1,'vo':2,'vy':3,'vg':4,'vb':5,'vv':6}

letters = input()
l, r = '', 'r'
for letter in letters:
	l,r= r, letter
	res += _map[l+r]
print(res)
