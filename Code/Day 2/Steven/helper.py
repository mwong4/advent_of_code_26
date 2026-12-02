#python3 "Day 2/Steven/helper.py"  
s = 'roygbv'
prefix = '{'
result = ''
suffix = '}'

for i in range(len(s)):
	result += '\n'
	for j in range(len(s)):
		result += "'" + s[i] + s[j] + "'" + f':{j-i if i < j else len(s)-i+j},'

print(prefix + result + suffix)