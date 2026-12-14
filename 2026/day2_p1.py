with open("day2.txt") as f:
    curr = 0
    dist = 0
    while 1:
        c = f.read(1)
        if not c:
            break
        mod: int
        match c:
            case "r":
                mod = 0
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
        if (curr % 6) == mod:
            dist += 6
        else:
            dist += (mod - curr) if mod > curr else (mod + 6 - curr)
            curr = mod
    print(dist)
