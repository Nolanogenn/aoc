file = 'in'
data = open(file).read().strip().split(',')

opposites = {
        'n' : 's',
        'e' : 'w',
        }

taken = {
        'n' : 0,
        's' : 0,
        'e' : 0,
        'w' : 0
        }


ans_2= 0

def dist(p1,p2):
    return abs(p1[0]-p2[0])+abs(p1[1]-p2[1])

ans_1= 0
maxDist = 0 
for step in data:
    for s in step:
        taken[s] += 1/len(step)
    for opposite in opposites:
        s = opposite
        t = opposites[opposite]
        newS = max(0, taken[s] - taken[t])
        newT = max(0, taken[t] - taken[s])
        taken[s] = newS
        taken[t] = newT
    _steps = sum(taken.values())
    if _steps >= maxDist:
        maxDist = _steps
   
ans_1 = sum(taken.values())
ans_2 = maxDist

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
