def remove_dupes(levels: list):
    for i in levels:
        while levels.count(i) > 1:
            levels.pop(levels.index(i, levels.index(i)+1))


def check(levels: list, count: int = 1) -> bool:
    leng = len(levels)
    i = 0
    while i < leng - 1:
        if not (abs(levels[i] - levels[i + 1]) <= 3 and abs(levels[i] - levels[i + 1]) >= 1):
            if count:
                print(levels)
                print(f"{levels[i]} {levels[i+1]}")
                if levels[i] == levels[i + 1]:
                    popind = i
                    i -= 1
                elif i == 0:
                    popind = 0
                    i -= 1
                elif i + 1 == len(levels) - 1:
                    popind = i + 1
                else:
                    return False
                levels.pop(popind)
                leng -= 1
                count -= 1
            else:
                return False
        i += 1
    return True


def asc_desc(levels: list):
    asc = [0, []]
    desc = [0, []]
    eq = {}
    equ = 0
    for i in range(0, len(levels) - 1):
        if levels[i] < levels[i + 1]:
            asc[0] += 1
            asc[1].append(i)
        elif levels[i] > levels[i + 1]:
            desc[0] += 1
            desc[1].append(i)
        if not levels[i] in eq.keys():
            eq[levels[i]] = 1
        else:
            eq[levels[i]] += 1
    if levels[-1] in eq.keys():
        eq[levels[-1]] += 1
    for i in eq.values():
        if i > 1:
            equ += i-1

    if equ:
        if desc[0] == 1:
            desc[0] += 1
        elif asc[0] == 1:
            asc[0] += 1
    return (asc > desc, asc, desc, equ)


safe = 0
total = 0
with open("input2.txt") as f:
    lines = f.readlines()
    for line in lines:
        count = 1
        levels = [int(i) for i in line.split()]
        asc, asc1, desc1, eq = asc_desc(levels)
        remove_dupes(levels)
        if (eq > 1):
            continue
        elif (eq == 1):
            count -= 1
        if (asc and desc1[0] <= 1) or (not asc and asc1[0] <= 1):
            if (desc1[0] == 1):
                if count:
                    levels.pop(desc1[1][0])
                    count -= 1
                else:
                    continue
            elif (asc1[0] == 1):
                if count:
                    levels.pop(asc1[1][0])
                    count -= 1
                else:
                    continue
            total += 1
            if check(levels, count):
                print(f"{lines.index(line)+1}")
                safe += 1
        # else:
        #    level_copy = [i for i in levels]
        #    count = max(remove(level_copy, True), remove(levels, False))
        #    if count >= 0:
        #        levels = level_copy if len(level_copy) > len(levels) else levels
        #        if check(levels, count):
        #            safe += 1

print(safe)
print(total)
