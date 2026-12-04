file = 'test'
data = open(file).read().strip()

ans_1= 0
ans_2= 0

openedGroups = 0
closedGroups = 0

openedGarbage = False
garbageCount = 0

char_i = 0
while char_i < len(data):
    char = data[char_i]
    if char == '!': char_i += 2
    elif not openedGarbage:
        if char == '{':openedGroups += 1
        elif char == '}' and openedGroups >= 1:
            ans_1 += openedGroups
            openedGroups -= 1
            closedGroups += 1
        elif char == '<': openedGarbage = True
        char_i += 1
    else:
        if char == '>':
            openedGarbage = False
            ans_2 += garbageCount
            garbageCount = 0
        else:
            garbageCount += 1
        char_i += 1

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
