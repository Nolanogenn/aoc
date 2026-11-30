file = 'in'
data = [int(x.strip()) for x in open(file).readlines()]

ans_1= 0
ans_2= 0

cursor = 0
while cursor <= len(data)-1:
    n = cursor + data[cursor]
    data[cursor] += 1
    cursor = n
    ans_1 += 1 

data = [int(x.strip()) for x in open(file).readlines()]
cursor = 0
while -1 < cursor < len(data):
    v = data[cursor]
    data[cursor] += 1-2*(v>=3)
    cursor += v
    ans_2 += 1 


print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
