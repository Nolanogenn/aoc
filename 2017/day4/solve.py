data = [x.strip().split() for x in open('in').readlines()]

ans_1= 0
ans_2= 0

for line in data:
    if len(line) == len(set(line)):
        ans_1 += 1
    sorts = [''.join(sorted(x)) for x in line]
    if len(sorts) == len(set(sorts)):
        ans_2 += 1
    

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
