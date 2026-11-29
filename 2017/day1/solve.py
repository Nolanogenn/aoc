x = open("in").read().strip()
halfway = len(x)//2

ans_1= 0
ans_2= 0

def getSum(x,diff):
    ans = 0
    l = len(x)
    for i in range(len(x)):
        tocheck = (i+diff)%l
        if x[i] == x[tocheck]:
            ans += int(x[i])
    return ans

ans_1 = getSum(x,1)
ans_2 = getSum(x,halfway)

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
