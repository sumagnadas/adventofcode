with open("day1.txt") as f:
    cnt = {}
    for line in f:
        v = int(line.strip())
        if cnt.get(v, 0):
            cnt[v] += 1
        else:
            cnt[v] = 1
    l = []
    for i in cnt:
        l.append((cnt[i], i))
    l = sorted(l)
    m = 1
    for _, x in l[-3:]:
        m *= x
    print(m)
