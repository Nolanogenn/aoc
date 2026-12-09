data = [x.strip().split() for x in open('test').readlines()]
grid = {}
for row in range(len(data)):
    for col in range(len(data[0][0])):
        grid[(row,col)] = data[row][0][col]

checks = {
    '|' : ((+1,0),(-1,0),('|','L','J'),('|', '7','F'),2),
    '-' : ((0,+1),(0,-1),('-','J','7'),('-','F','L'),3),
    'F' : ((+1,0),(0,+1),('|','L','J'),('-','7','J'),5),
    '7' : ((+1,0),(0,-1),('|','J','L'),('-','L','F'),7),
    'J' : ((-1,0),(0,-1),('|','7','F'),('-','F','L'),13),
    'L' : ((0,+1),(-1,0),('-','7','J'),('|','7','F'),11),
}

def get_poss(pos, grid):
    possible = set()
    needed = set()
    for d in checks:
        dir = checks[d]
        a = grid.get((pos[0]+dir[0][0], pos[1]+dir[0][1]))
        b = grid.get((pos[0]+dir[1][0], pos[1]+dir[1][1]))
        flowing = (a in dir[2], b in dir[3])
        if all(flowing):
            return set(), set([d])
        if a in dir[2] and b == '.':
            needed.add(d)
        elif b in dir[3] and a == '.':
            needed.add(d)
        elif a == '.' and b == '.':
            possible.add(d)
    return possible, needed

H = len(data)
W = len(data[0][0])

stop = False
while not stop:
    toAdd = []
    toCheck = [x for x in grid if grid[x] == '.']
    for elem in toCheck:
        p,n = get_poss(elem,grid)
        if len(n) == 1:
            toAdd.append((elem,n.pop()))
        elif len(n) == 0 and len(p) == 1:
            toAdd.append((elem,p.pop()))
    if not toAdd:
        stop = True
    for elem in toAdd:
        grid[elem[0]] = elem[1]
def compute_ms(grid):
    v = 0
    for pos in grid:
        k = checks.get(grid[pos],[0])[-1]
        factor = 1 + pos[0] + pos[1]*1000
        v += factor *k
    return v
ans_1 = compute_ms(grid)
print(ans_1)

starting = (0,0)
seen=set([(0,0)])
possDir = {}
for x in grid:
    p,n = get_poss(x,grid)
    if n:
        possDir[x] = n
    else:
        possDir[x] = p
def checkNext(origPos,pos,origGrid,grid,origPoss,possDir,seen):
    if grid[pos] not in ['.','#']:
        print(pos, grid[pos])
        dir = checks[grid[pos]]
        n = (pos[0]+dir[0][0], pos[1]+dir[0][1])
        m = (pos[0]+dir[1][0], pos[1]+dir[1][1])
        if n == (0,0):
            return (True, grid)
        c = (n in seen,m in seen)
        if all(c):
            possDir[origPos].remove(grid[origPos])
            return checkNext(origPos,origPos,origGrid,origGrid,possDir,possDir,seen)
        elif c == [False,True]:
            seen.add(n)
            return checkNext(origPos,n,origGrid,grid,origPoss,possDir,seen)
        else:
            seen.add(m)
            return checkNext(origPos,m,origGrid,grid,origPoss,possDir,seen)
    elif grid[pos] == '#':
        possDir[origPos].remove(grid[origPos])
        return checkNext(origPos,origPos,origGrid,origGrid,possDir,possDir,seen)
    else:
        p,n = get_poss(x,grid)
        _possDir = dict(possDir)
        if n:
            _possDir[x] = n
        else:
            _possDir[x] = p
        p = _possDir[pos]
        for elem in p:
            _grid = dict(grid)
            _grid[pos] = elem
            return checkNext(pos,pos,grid,_grid,possDir,_possDir,seen)

x = checkNext((0,0),(0,0),grid,grid,possDir,possDir,set())
        
