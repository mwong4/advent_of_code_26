_set = set([0])

def a1(curr: int, action: str) -> int:
	if curr == 0:
		return int(action)
	return int(str(curr) + action)

def a2(curr: int, action: str) -> int:
	action = action.strip('*')
	if curr == 0:
		return 0
	return curr * int(action)

def a3(curr: int, action: str):
	action = action.strip('/')
	return curr // int(action)

def a4(curr: int, action: str) -> int:
	a1, a2 = action.split('->')
	curr = str(curr)
	return int(''.join([a2 if x == a1 else x for x in curr]))

def a5(curr: int, action: str) -> int:
	return int("{0:o}".format(curr))

def a6(curr: int, action: str) -> int:
	if curr < 10:
		return 0
	curr = str(curr)
	return int(curr[:len(curr)-1])

def do_action(curr: int, action: str) -> int:
	action = action.strip('[]')
	if '*' in action:
		return a2(curr, action)
	elif '/' in action:
		return a3(curr, action)
	elif '->' in action:
		return a4(curr, action)
	elif 'oct' in action:
		return a5(curr, action)
	elif 'bksp' in action:
		return a6(curr, action)
	return a1(curr,action) # Default

actions = input().split()
def solve(curr, depth):
	if not curr in _set:
		_set.add(curr)
	if depth == 3:
		return
	for action in actions:
		solve(do_action(curr, action), depth+1)
solve(0,0)
print(sum(list(_set)))
