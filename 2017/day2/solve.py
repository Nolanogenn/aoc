data = [x.strip() for x in open('in').readlines()]

ans_1= 0
ans_2= 0

for line in data:
    i = [int(j) for j in line.split('\t')]
    l = len(i)
    ans_1 += max(i) - min(i)
    divs = []
    for elem_k in range(l):
        k = i[elem_k]
        for elem_z in range(elem_k+1,l):
            z = i[elem_z]
            if z%k == 0:
                divs = [z, k]
            elif k%z == 0 :
                divs = [k, z]
    ans_2 += divs[0]/divs[1] 

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
