file = 'in'
data = [x.strip() for x in open(file).readlines()]

ans_1= 0
ans_2= 0

grid = {}

def bfs(s):
    dist = {s:0}
    q = [s]
    for elem in q:
        for elem2 in graph[elem]:
            if elem2 not in dist:
                dist[elem2] = dist[elem]+1
                q.append(elem2)
    return dist

for line in data:
    source,targets = line.split('-')
    if source not in grid: grid[source] = set()
    for t in targets.split(','):
        if t not in grid: grid[t] = set()
        grid[source].add(t)
        grid[t].add(source)

graph = dict(grid)
centerFound = False
angles = [x for x in grid if len(grid[x]) == 2]
topLeft = angles[0]

while not centerFound:
    outer = set([j for x in angles for j in grid[x]])
    if len(outer) == 4:
        elems = [j for k in outer for j in grid[k]]
        counted = {elems.count(k):k for k in elems}
        ans_1 = counted[4]
        centerFound = True
    else:
        newGrid = {}
        for elem in grid:
            if elem not in angles and elem not in outer:
                newGrid[elem] = [x for x in grid[elem]
                                 if x not in angles
                                 and x not in outer]
        grid = newGrid
        angles = [x for x in grid if len(grid[x]) == 2]
print(f"SOLUTION FOR PART1: {ans_1}")

refs = {'1':(47,30),'2':(29,59),'3':(56,35)}
refs = {k: (v, bfs(k)) for k, v in refs.items()}

def triangulate(node):
    coords = None
    for ref, ((x,y),dists) in refs.items():
        d = dists[node]
        c = set()
        for dx in range(d+1):
            dy = d-dx
            c.add((x+dx,y+dy))
            c.add((x+dx,y-dy))
            c.add((x-dx,y+dy))
            c.add((x-dx,y-dy))
        if not coords:
            coords = c
        else:
            coords &= c
    return coords

while True:
    coords = triangulate('2026')
    if len(coords) == 1:
        break
    for node in graph:
        if node in refs:
            continue
        coords = triangulate(node)
        if len(coords) == 1:
            refs[node] = (coords.pop(), bfs(node))
            break

ans_2 = coords.pop()
print(f"SOLUTION FOR PART2: {ans_2}")
