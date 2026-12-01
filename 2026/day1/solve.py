file = 'in'
data = [int(x.strip()) for x in open(file).readlines()]

ans_1= 0
ans_2= 0

s = sorted(set(data), key=lambda x: data.count(x))
ans_1 = s[-2] * s[-1] * s[-3]
ans_2 = s[0] * s[1] * s[2]

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
