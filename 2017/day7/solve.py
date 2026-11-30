file = 'in'
data = [x.strip() for x in open(file).readlines()]

ans_1= 0
ans_2= 0

graph = {}
weights = {}

for line in data:
    nodes = line.split(' -> ')
    source = nodes[0].split(' ')[0]
    weight = nodes[0].split(' ')[1]
    weights[source] = int(weight[1:-1])
    if len(nodes) > 1:
        graph[source] = nodes[1].split(', ')
    else:
        graph[source] = []

tocheck = [x for x in graph if graph[x] == []]
seen = set()
while tocheck:
    x = tocheck[0]
    seen.add(x)
    tocheck = tocheck[1:]
    torem = [n for n in graph if x in graph[n]]
    for node in torem:
        graph[node].remove(x)
    tocheck = [x for x in graph if graph[x] == [] and x not in seen]

ans_1 = x

graph = {}
weights = {}
for line in data:
    nodes = line.split(' -> ')
    source = nodes[0].split(' ')[0]
    weight = nodes[0].split(' ')[1]
    weights[source] = int(weight[1:-1])
    if len(nodes) > 1:
        graph[source] = nodes[1].split(', ')
    else:
        graph[source] = []

graphWeights = {}
for node in graph:
    w = weights[node]
    toAdd = graph[node]
    while toAdd:
        check = toAdd[0]
        toAdd = toAdd[1:]
        w += weights[check]
        toAdd.extend(graph[check])
    graphWeights[node] = w

found = False
currNode = ans_1
while not found:
    ws = [graphWeights[x] for x in graph[currNode]]
    nodes = [x for x in graph[currNode]]
    _currNode = [
            nodes[i] for i in range(len(ws))
            if ws.count(ws[i])==1
            ]
    if _currNode == []:
        found = True
    else:
        currNode = _currNode[0]
        _tar = [
                i for i in ws
                if ws.count(i)>1
                ][0]

ans_2 = _tar - sum(ws)

print(f"SOLUTION FOR PART1: {ans_1}")
print(f"SOLUTION FOR PART2: {ans_2}")
