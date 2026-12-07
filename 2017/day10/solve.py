file = 'test'

ans_1= 0
ans_2= 0

m = 256
def oneRound(skip, currPos, l,data):
    for instr in data:
        ids = [i%(m) for i in range(currPos, currPos + instr)]
        r = list(reversed([l[i] for i in ids]))
        tochange = [(ids[i], r[i]) for i in range(len(ids))]
        for elem in tochange:
            l[elem[0]] = elem[1]
        currPos += instr + skip
        skip += 1
    return skip, currPos, l

data = [int(x) for x in open(file).read().strip().split(',')]
_,_,l = oneRound(0,0,list(range(m)),data)
ans_1 = l[0]*l[1]

to_add = [17,31,73,47,23]
b_ascii = [ord(char) for char in open(file).read().strip()]+to_add

skip = 0
currPos = 0
l = list(range(m))
for _ in range(64):
    skip, currPos, l = oneRound(skip,currPos,l,b_ascii)

def dense(l):
    xor = 0
    for elem in l:
        xor ^= elem
    return xor

toMap = [l[i:i+16] for i in list(range(256))[::16]]
hashes = [dense(x) for x in toMap]
h = [hex(x) for x in hashes]
ans_2 = ''.join([x[2:] for x in h])


print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
