with open("day3.txt") as f:
    l = []
    for line in f:
        l.append(line.strip())
    sq = 0
    for i in range(len(l)):
        for j in range(len(l[i])):
            for k in range(1, min(len(l[i]) - j, len(l) - i)):
                if l[i][j] == l[i + k][j] == l[i][j + k] == l[i + k][j + k] == "#":
                    sq += 1
    print(sq)
