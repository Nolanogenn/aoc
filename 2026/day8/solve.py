file = 'in'
data = [x.strip().split(':')[1] for x in open(file).readlines()]
ans_1= 0
ans_2= 0

seed,start_at,l = data[0].strip(), int(data[1]), int(data[2])
def getNumAtStep(step):
    return (step*(step+1))//2
def getStepToReach(n,start_at):
    step = 0
    x = 0
    while start_at+x < n:
        step += 1
        x = getNumAtStep(step)
    return step,start_at+getNumAtStep(step-1),start_at+x
cache = {}
def getPsw(start_at, l):
    psw = ''
    to_reach = start_at+l
    for i in range(start_at,to_reach):
        cached = False
        for elem in cache:
            if elem[0]<=i<elem[1]:
                step,m,n = cache[elem]
                cached = True
        if not cached:
            step,m,n = getStepToReach(i, len(seed))
            cache[(m,n)] = (step,m,n)
        pos = step + (n-i)
        while pos >= len(seed):
            step,m,n = getStepToReach(pos, len(seed))
            pos = step+(n-pos)
        psw = psw+seed[pos-1]
    return psw
ans_1 = getPsw(start_at,l)
print(f"SOLUTION FOR PART1: {ans_1}")
ans_2 = getPsw(start_at+100000000000000,l)
print(f"SOLUTION FOR PART2: {ans_2}")
