import sys
sys.setrecursionlimit(30**6)

data = [x.strip().split() for x in open('in').readlines()]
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
print('===')

def hash_grid(grid):
    return ''.join(grid.values())

pos = (0,0)
seen = set([hash_grid(grid)])
checkpoints = []
visited = set([x for x in grid if grid[x] == '#'])

stop = False
while not stop:
    symbol = grid[pos]
    if symbol not in ['.','#']:
        visited.add(pos)
        d = checks[symbol]
        a = (pos[0]+d[0][0],pos[1]+d[0][1]) 
        b = (pos[0]+d[1][0],pos[1]+d[1][1]) 
        if all([grid.get(x,'#') == '#' for x in (a,b)]):
            pos,grid,visited = checkpoints.pop(-1)
            continue
        if a not in visited:
            pos = a
            continue
        if b not in visited:
            pos = b
            continue
        if (a == (0,0) or b == (0,0)) and len(visited) == len(list(grid.keys())):
            stop = True
            break
        pos,grid,visited = checkpoints.pop(-1)
    else:
        p,n = get_poss(pos,grid)
        check = n if n else p if p else []
        for dd in check:
            grid[pos] = dd
            hashed = hash_grid(grid)
            if hashed not in seen:
                seen.add(hashed)
                checkpoints.append([pos, dict(grid), set(visited)])
                continue
        pos, grid, visited = checkpoints.pop(-1)
ans_2 = compute_ms(grid)
print(f"ans 2: {ans_2}")
