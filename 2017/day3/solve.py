target = int(open('in').read().strip())

ans_1= 0
ans_2= 0

base = 1
steps = 0
while base**2 < target:
    base = base+2
    steps += 1

edges = [
        (base-2)**2+(steps*(i+1))
        for i in range(8)
        ]
edges = [edges[0], edges[2],edges[4], edges[6]]
for e in edges:
    if abs(target-e)<=steps:
        ans_1 = steps + abs(target-e)
        break

dirs = [(0,1),(-1,0),(0,-1),(1,0)]
diags = [(1,1),(-1,-1),(-1,1),(1,-1)]
def getAdjs(n,vs):
    adjs = [(n[0]+d[0], n[1]+d[1])
            for d in dirs+diags]
    adjs = [vs[a] for a in adjs if a in vs]
    return sum(adjs)

currDir = 0
pos = (0,0)
spiral = [1]
v = 1
vs = {(0,0):1}

while v <= target:
   d = dirs[currDir] 
   pos = (pos[0]+d[0], pos[1]+d[1])
   v = getAdjs(pos,vs)
   vs[pos] = v
   _d = dirs[(currDir+1)%4]
   if (pos[0]+_d[0],pos[1]+_d[1]) not in vs:
       currDir = (currDir+1)%4

ans_2 = getAdjs(pos,vs)

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
