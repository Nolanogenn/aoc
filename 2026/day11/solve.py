file = 'test'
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
        return (add,int(y))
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

for i in range(-1000,+1000):
    print(i, runOnce(i))

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
