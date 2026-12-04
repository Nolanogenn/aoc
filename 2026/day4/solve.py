file = 'in'
data = [x.strip() for x in open(file).readlines()]

ans_1= 0
ans_2= 0

def getMinString(line):
    known_letters = [x for x in line if x != '?']
    if known_letters == []: return (1,'any')
    line_l = len(line)
    return checkChars(line,known_letters)

def checkLen(i, line):
    used = {}
    for char_i in range(len(line)):
        pos = char_i%i
        char = line[char_i]
        if char == '?': pass
        elif pos not in used: used[pos] = char
        elif used[pos] != char : return False
    return True

def getMinString(line):
    for i in range(1,len(line)):
        if _checkLen(i, line): return i
    return len(line)


for line in data:
    toadd = _getMinString(line)
    ans_1+= toadd
print(f"SOLUTION FOR PART1: {ans_1}")

single_barcode = ''.join(data)
ans_2 = _getMinString(single_barcode)

print(f"SOLUTION FOR PART2: {ans_2}")
