file = 'in'
data = open(file).read().strip()

s = 'roygbv'
def getDist(c1,c2):
    if c1 == c2:
        return 6
    return (s.index(c2)-s.index(c1))%6
def getSteps(data):
    ans = 0 
    oldChar = 'r'
    for currChar in data:
        ans += cache[oldChar][currChar]
        oldChar = currChar
    return ans
cache  = {
        char : {
        char2 : getDist(char, char2) for char2 in s
        }
        for char in s
        }
ans_1 = getSteps(data)
#######
oldChar = 'r'
_data = list(data)
sortedS = ''
while _data:
    sortedSplit = sorted(
            _data,
            key=lambda x: cache[oldChar][x],
            reverse=True)
    oldChar = sortedSplit[0]
    sortedS += oldChar
    _data = sortedSplit[1:]
ans_2 = getSteps(sortedS)

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
