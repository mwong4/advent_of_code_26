from sys import stdin

def min_instruction_length(barcode):
    for l in range(1, len(barcode)):
        chars = ["" for _ in range(l)]
        flag = True
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            if chars[i % l] == "":
                chars[i % l] = c
                continue
            if chars[i % l] == c:
                continue
            flag = False
            break
        if flag:
            return l
    return len(barcode)

total_line = ""
for line in stdin:
    total_line += line.strip()
print(min_instruction_length(total_line))
