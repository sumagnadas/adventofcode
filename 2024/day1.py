list1 = []
list2 = []
with open("input1.txt") as f:
    lines = f.readlines()
    for line in lines:
        x, y = line.split()
        print(f"{x} {y}")
        list1.append(int(x))
        list2.append(int(y))
list1.sort()
list2.sort()
sim = dict()
sum = 0
for i in range(0, len(list1)):
    if not list1[i] in sim.keys():
        sim[list1[i]] = list2.count(list1[i])
    sum += list1[i] * sim[list1[i]]
print(sum)
