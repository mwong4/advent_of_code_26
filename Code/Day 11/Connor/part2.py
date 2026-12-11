from sys import stdin

commands = [line.strip() for line in stdin]

def bin_filter(lst, fun, target, bound):
    max = len(lst) - 1
    min = 0
    useful_bound = bound
    if fun(useful_bound) != target:
        if fun(useful_bound + 1) == target:
            useful_bound += 1
        else:
            useful_bound -= 1
    if fun(lst[max][0]) == fun(lst[min][0]):
        if fun(lst[min][0]) == target:
            if fun(lst[max][1]) != target:
                lst[max][1] = useful_bound
            return lst
        elif fun(lst[max][1]) == target:
            if fun(lst[max][0]) != target:
                lst[max][0] = useful_bound
            return [lst[max]]
        else:
            return []
    while max - min > 1:
        mid = (max + min) // 2
        if fun(lst[max][0]) == fun(lst[mid][0]):
            max = mid
        else:
            min = mid
    if fun(lst[min][0]) == target:
        if fun(lst[min][1]) != target:
            lst[min][1] = useful_bound
        return lst[:min+1]
    else:
        if fun(lst[min][1]) == target:
            if fun(lst[min][0]) != target:
                lst[min][0] = useful_bound
            return lst[min:]
        #else
        return lst[min+1:]

def finish_merge(total, range, remaining):
    i = 0
    if remaining != [] and range[1] + 1 >= remaining[0][0]:
        range[1] = max(remaining[0][1], range[1])
        i = 1
    total.append(range)
    total += remaining[i:]
    return total

def merge_lists(lst1, lst2):
    if lst1 == []:
        return lst2
    if lst2 == []:
        return lst1
    i = 0
    j = 0
    total = []
    while True:
        # get seed
        range = [None, None]
        if lst1[i][0] == lst2[j][0]:
            range[0] = lst1[i][0]
            range[1] = max(lst1[i][1], lst2[j][1])
            i += 1
            j += 1
            if i == len(lst1):
                return finish_merge(total, range, lst2[j:])
            if j == len(lst2):
                return finish_merge(total, range, lst1[i:])
        elif lst1[i][0] < lst2[j][0]:
            range[0], range[1] = lst1[i][0], lst1[i][1]
            i += 1
            if i == len(lst1):
                return finish_merge(total, range, lst2[j:])
        else: # lst1[i][0] > lst2[j][0]
            range[0], range[1] = lst2[j][0], lst2[j][1]
            j += 1
            if j == len(lst2):
                return finish_merge(total, range, lst1[i:])
        flag = True
        while flag:
            flag = False
            if lst1[i][0] <= range[1] + 1:
                range[1] = max(lst1[i][1], range[1])
                i += 1
                flag = True
                if i == len(lst1):
                    return finish_merge(total, range, lst2[j:])
            if lst2[j][0] <= range[1] + 1:
                range[1] = max(lst2[j][1], range[1])
                j += 1
                flag = True
                if j == len(lst2):
                    return finish_merge(total, range, lst1[i:])
        total.append(range)

def unapply(id, commands):
    options = [[id, id]]
    for i, c in enumerate(reversed(commands)):
        condition = None
        bound = 0
        if "if" in c:
            parts = c.split(" if ")
            c = parts[0]
            condition = eval("lambda acc: " + parts[1])
            bound = int(''.join([x for x in parts[1] if x.isdigit() or x == '-']))
        new_options = []
        if " + " in c:
            computed_val = int(c.split(" + ")[1])
            new_options = list(map(lambda x: [x[0] - computed_val, x[1] - computed_val], options))
        else: # acc = acc - val
            computed_val = int(c.split(" = ")[1].split(" - ")[0])
            new_options = list(map(lambda x: [computed_val - x[1], computed_val - x[0]], reversed(options)))
        if condition:
            filtered_old = bin_filter(options, condition, False, bound)
            filtered_new = bin_filter(new_options, condition, True, bound)
            new_options = merge_lists(filtered_old, filtered_new)
        options = new_options
    return sum([x[1] - x[0] + 1 for x in options])

print(unapply(2026, commands))
