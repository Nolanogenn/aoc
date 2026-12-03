file = 'in'
data = [x.strip() for x in open(file).readlines()]

ans_1= 0
ans_2= 0

tofind = ['#','#','#','#']
h = len(data)
mH = h-2
w = len(data[0])
mW = w-1
seen = set()
data = {
        (i,j):data[i][j]
        for i in range(h)
        for j in range(w)
        }

for i in range(h):
    for j in range(w):
        curr = (i,j)
        rem = max(i,j)
        if data.get(curr) == '#':
            for sh in range(1,h-rem):
                pos = [
                        (curr[0],curr[1]),
                        (curr[0]+sh,curr[1]),
                        (curr[0],curr[1]+sh),
                        (curr[0]+sh,curr[1]+sh),
                        ]
                tree = True
                for p in pos:
                    if data.get(p, '.') != '#':
                        tree = False
                        break
                if tree: ans_1 += 1
print(f"SOLUTION FOR PART1: {ans_1}")
### part 2
for i in range(h):
    for j in range(w):
        curr = (i,j)
        rem = max(i,j)
        if data.get(curr) == '#':
            for sh in range(1,h):
                for rot in range(j+1):
                    pos = [
                            (curr[0],curr[1]),
                            (curr[0]+sh,curr[1]-rot),
                            (curr[0]+rot,curr[1]+sh),
                            (curr[0]+sh+rot,curr[1]-rot+sh)
                            ]
                    tree = True
                    for p in pos:
                        if data.get(p, '.') != '#':
                            tree = False
                            break
                    if tree: ans_2 += 1

print(f"SOLUTION FOR PART2: {ans_2}")
