with open("day2.txt") as f:
    curr = 0
    dist = 0
    l = []
    while 1:
        c = f.read(1)
        if not c:
            break
        mod: int
        match c:
            case "r":
                mod = 6
            case "o":
                mod = 1
            case "y":
                mod = 2
            case "g":
                mod = 3
            case "b":
                mod = 4
            case "v":
                mod = 5
        l.append(mod)
    l = sorted(l)
    for pos in l[::-1]:
        match pos:
            case 6:
                print("r")
            case 5:
                print("v")
            case 4:
                print("b")
            case 3:
                print("g")
            case 2:
                print("y")
            case 1:
                print("o")
        # pos %= 6
        mod = pos % 6
        if (curr % 6) == mod:
            # print(mod, c, curr, 6)
            dist += 6
        else:
            # print(mod, c, curr, (mod - curr) if mod > curr else (mod + 6 - curr))
            dist += (mod - curr) if mod > curr else (mod + 6 - curr)
            curr = mod
    print(dist)
