file = 'in'
data = [x.strip().split(' = ')[1] for x in open(file).readlines()]
instructions = []

ans_1= 0
ans_2= 0

def add(v,ans):
    ans += v
    return ans
def subtract(v,ans):
    ans = v - ans
    return ans
def checkLess(v,ans):
    return ans < v
def checkGreater(v,ans):
    return ans > v
def noCond(v,ans):
    return True

def parseInstruction(_instr):
    operator = ' + ' if ' + ' in _instr else ' - '
    x,y = _instr.split(operator)
    if operator == ' + ':
        return (add,int(y),subtract)
    return (subtract,int(x))

def parseCondition(_cond):
    operator = '<' if '<' in _cond else '>'
    v = int(_cond.split(operator)[1])
    if operator == '<':
        return (checkLess,v)
    return (checkGreater,v)

parsed = []
for line in data:
    condition = instruction = ()
    if 'if' in line:
        instruction, condition = line.split(' if ')
        instr = parseInstruction(instruction)
        cond = parseCondition(condition)
    else:
        instr = parseInstruction(line)
        cond = (noCond,0)
    parsed.append((cond,instr))

def runOnce(n):
    for (cond,instr) in parsed:
        if cond[0](cond[1],n):
            n = instr[0](instr[1],n)
    return n

ans_1 = runOnce(2026)
print(f"SOLUTION FOR PART1: {ans_1}")

def joinOverlap(n):
    n = list(set(n))
    _n = []
    skip = set()
    for i in range(len(n)):
        if i in skip:
            continue
        if i == len(n)-1:
            _n.append(n[i])
        else:
            if (n[i][1]-n[i+1][0]+1) == 0:
                _n.append((n[i][0],n[i+1][1]))
                skip.add(i+1)
            else:
                _n.append(n[i])
    if skip:
        return joinOverlap(_n)
    return _n

def reverseSub(r,v):
    return  (v-r[1],v-r[0])

def reverseAdd(r,v):
    return (r[0]-v,r[1]-v)


sol = [(2026,2026)]
it = 0
for c,i in parsed[::-1]:
    n = []
    if c[0] == noCond:
        n = [reverseAdd(k,i[1]) for k in sol] if i[0] == add else [reverseSub(k,i[1]) for k in sol]
    else:
        for k in sol:
            false_part = (max(k[0],c[1]),k[1]) if c[0] == checkLess else (k[0],min(k[1],c[1]))
            j = reverseAdd(k,i[1]) if i[0] == add else reverseSub(k,i[1])
            true_part = (j[0],min(c[1]-1,j[1])) if c[0] == checkLess else (max(j[0],c[1]+1),j[1])
            if false_part[0] <= false_part[1]:
                n.append(false_part)
            if true_part[0] <= true_part[1]:
                n.append(true_part)
    sol = joinOverlap(sorted(n))
    it += 1
r = [x for x in sol if x[0] != x[1]]
ans_2 = sum([x[1]-x[0]+1 for x in sol])
print(f"SOLUTION FOR PART2: {ans_2}")
