import numpy as np

file='in'
data = open(file).read().strip().split('\t')
data = [int(x) for x in data]

def getNewState(state,l):
    r_i = np.argmax(state)
    r = max(state)
    _state = list(state)
    _state[r_i] = 0
    offset = 1
    while r > 0:
        _state[(r_i+offset)%(l+1)] += 1 
        offset += 1
        r -= 1
    return _state

ans_1= 0
ans_2= 0
state = data
state_k = ':'.join([str(x) for x in state])
l = len(state)-1
seen = {}

while state_k not in seen:
    seen[state_k] = ans_1
    state = getNewState(state,l)
    state_k = ':'.join([str(x) for x in state])
    ans_1 += 1

ans_2 = ans_1 -  seen[state_k]


print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
