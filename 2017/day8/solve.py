file = 'in'
data = [x.strip() for x in open(file).readlines()]

ans_1= 0
ans_2= 0

instructions = []
variables = {}

def checkConditional(cond, variables):
    k = int(variables[cond[0]])
    v = int(cond[2])
    c = cond[1]
    if c == '>':
        return k > v
    if c == '<':
        return k < v
    if c == '>=':
        return k >= v
    if c == '<=':
        return k <= v
    if c == '==':
        return k == v
    if c == '!=':
        return k != v
    
tmpMax = 0
for line in data:
    instruction, condition = line.split(' if ')
    instruction = instruction.split()
    condition = condition.split()
    var1 = instruction[0]
    var2 = condition[0]
    if var1 not in variables:
        variables[var1] = 0
    if var2 not in variables:
        variables[var2] = 0
    if checkConditional(condition, variables):
        if instruction[1] == 'inc':
            variables[var1] += int(instruction[2])
        else:
            variables[var1] -= int(instruction[2])
        if variables[var1] >= tmpMax:
            tmpMax = variables[var1]


ans_1 = [v for k,v in sorted(variables.items(), key=lambda x: x[1], reverse=True)][0]
ans_2 = tmpMax
print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
