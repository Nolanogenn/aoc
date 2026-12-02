file = 'in'
data = open(file).read().strip()

ans_1= 0
ans_2= 0

s = 'roygbv'
def getDist(c1,c2):
    if c1 == c2:
        return 6
    return (s.index(c2)-s.index(c1))%6
cache  = {
        char : {
            char2 : getDist(char, char2) for char2 in s
            }
        for char in s
        }
oldChar = 'r'
for currChar in data:
    ans_1 += cache[oldChar][currChar]
    oldChar = currChar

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

oldChar = 'r'
for currChar in sortedS:
    ans_2 += cache[oldChar][currChar]
    oldChar = currChar
print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
