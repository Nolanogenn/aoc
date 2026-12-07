from collections import defaultdict
from z3 import Solver, FreshReal
file = 'in'
data = [x.strip() for x in open(file).readlines()]
deps = []
coords = {}

ans_1= 0
ans_2= 0

def parse(line):
    splitted = line.split()
    subj = splitted[0]
    if 'is at' in line:
        pos = [int(x) for x in splitted[-1].split(',')]
        return (subj, 'NO-DEP', pos)
    elif 'is between' in line:
        s = splitted[-3]
        t = splitted[-1]
        return (subj, 'BETWEEN',(s,t))
    else:
        dist = [int(x) for x in splitted[2].split(',')]
        dep_on = splitted[-1]
        return (subj,'AT',(dist,dep_on))

def addDeps(dep,currDeps):
    if dep[0] == 'AT':
        currDeps.append(dep[1][-1])
    elif dep[0] == 'BETWEEN':
        currDeps.append(dep[1][0])
        currDeps.append(dep[1][1])
    return currDeps

deps = {}
for line in data:
    parsed = parse(line)
    deps[parsed[0]] = (parsed[1],parsed[2])

solver = Solver()
ps = defaultdict(lambda: (FreshReal(), FreshReal()))
for dep in deps:
    if deps[dep][0] == 'NO-DEP':
        x,y = map(int, deps[dep][1])
    elif deps[dep][0] == 'AT':
        dx,dy = deps[dep][1][0]
        bx,by = ps[deps[dep][1][1]]
        x,y = bx+dx, by+dy
    else:
        ax,ay = ps[deps[dep][1][0]]
        bx,by = ps[deps[dep][1][1]]
        x,y = (ax+bx)/2, (ay+by)/2
    px,py = ps[dep]
    solver.add(px == x, py == y)
solver.check()
model = solver.model()
ans_1 = list(model[coord] for coord in ps['SHOVEL'])
ans_2 = list(model[coord] for coord in ps['X'])
print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
