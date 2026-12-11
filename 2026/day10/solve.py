file = 'in'
grids = open(file).read().strip().split('\n\n')
grids = [x.split('\n') for x in grids]

ans_1= 1
ans_2= 1
dirs = {
        'L' : (0,-1),
        'R' : (0,+1),
        'U' : (-1,0),
        'D' : (+1,0)
        }

def findPoints(grid):
    robots = []
    crystals = []
    for i in range(H):
        for j in range(W):
            cell = grid[(i,j)]
            if cell == '@':
                robots.append((i,j))
            elif cell == 'S':
                crystals.append((i,j))
    return robots,crystals

def getnext(pos,grid,d):
    if grid[pos] == '#':
        return ()
    n = (
            (pos[0]+1,pos[1]),
            (pos[0]-1,pos[1]),
            (pos[0],pos[1]+1),
            (pos[0],pos[1]-1)
            )
    toret = set(
            ((p[0],p[1]), d+1) for p in n
            if grid.get(p,'#') != '#'
            )
    return toret

def bfs(pos,target,grid):
    dists = {pos: 0}
    ns = getnext(pos,grid,0)
    while ns:
        n,d = ns.pop()
        if n not in dists:
            dists[n] = d
        for elem in getnext(n,grid,d):
            if elem[0] not in dists:
                ns.add(elem)
    return dists.get(target,99999)

def dist(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def move(pos, d, grid,cache_mov):
    if (pos,d) in cache_mov:
        return cache_mov[(pos,d)]
    _pos = (pos[0]+dirs[d][0], pos[1]+dirs[d][1])
    if grid.get(_pos,'#') != '#':
        toret = _pos
    else:
        toret = pos
    cache_mov[(pos,d)] = toret
    return toret

def getScore(sit,dists,cache):
    if sit in cache:
        return cache[sit]
    cache[sit] = min([dists.get(p,999) for p in sit])
    return cache[sit]

def getClosestCrystal(pos,crystals,grid):
    d = [bfs(pos,c,grid) for c in crystals] 
    m = min(d)
    i = [i for i,x in enumerate(d) if x == m][0]
    return m,crystals[i]

def hashSit(sit):
    toret = ';'.join([','.join([str(i) for i in p]) for p in sit])
    return toret

grid_n = 0
for grid in grids:
    print(f"working on grid num: {grid_n}")
    H = len(grid)
    W = len(grid[0])
    v = 0
    grid_d = {(i,j): grid[i][j] for i in range(H) for j in range(W)}
    robots, crystals = findPoints(grid_d)
    dists = {}
    m_dists = {}
    for i in range(H):
        for j in range(W):
            dists[(i,j)],c = getClosestCrystal((i,j),crystals,grid_d)
            m_dists[(i,j)] = dist((i,j),c)
    for robot in robots:
        v += dists[robot]
    ans_1 *= v
    print("got ans 1 moving on to ans 2")
    cache = {}
    cache_mov = {}
    robots = tuple(robots)
    crystals = tuple(crystals)
    o = [robots]
    c = set()
    f = {robots: 0}
    g = {robots: 0}
    came_from = {robots:''}
    visited = set([robots])
    i = 0
    while o:
        o.sort(key=f.get)
        current = o.pop(0)
        visited.add(current)
        path = came_from[current]
        for d in dirs:
            nSit = tuple(move(p,d,grid_d,cache_mov) for p in current)
            if nSit not in visited:
                if nSit == crystals:
                    print(f"updating ans_2 with: {len(path)+1}")
                    ans_2 *= len(path)+1
                    o = []
                    break
                tentative_g_score = g[current] + 1
                tentative_f = tentative_g_score + getScore(nSit,m_dists,cache)
                if tentative_f < f.get(nSit,99):
                    came_from[nSit] = path + d
                    g[nSit] = tentative_g_score
                    f[nSit] = tentative_f
                    if nSit not in o:
                        o.append(nSit)
    grid_n += 1

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
