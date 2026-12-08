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

deps = {}
for line in data:
    parsed = parse(line)
    if parsed[0] not in deps:
        deps[parsed[0]] = []
    deps[parsed[0]].append((parsed[1],parsed[2]))

solver = Solver()
ps = defaultdict(lambda: (FreshReal(), FreshReal()))
for dep in deps:
    for d in deps[dep]:
        match d[0]:
            case 'NO-DEP':
                x,y = map(int, d[1])
            case 'AT':
                dx,dy = d[1][0]
                bx,by = ps[d[1][1]]
                x,y = bx+dx, by+dy
            case 'BETWEEN':
                ax,ay = ps[d[1][0]]
                bx,by = ps[d[1][1]]
                x,y = (ax+bx)/2, (ay+by)/2
        px,py = ps[dep]
        solver.add(px == x, py == y)
solver.check()
model = solver.model()
ans_1 = list(model[coord] for coord in ps['SHOVEL'])
ans_2 = list(model[coord] for coord in ps['X'])
print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
