graph = {}
values = {}

with open("input.txt", "r") as f:
    for line in f:
        sections = line.rstrip().split(' ')
        node = sections[0]

        if sections[2] == 'at':
            graph[node] = []
            values[node] = list(map(int, sections[3].split(',')))
        elif sections[2] == 'between':
            graph[node] = [sections[3], sections[5]]
            values[node] = None
        else:
            graph[node] = [sections[4]]
            values[node] = list(map(int, sections[2].split(',')))

def calculate(node):
    if not graph[node]:
        return values[node]

    if len(graph[node]) == 1:
        child = calculate(graph[node][0])
        current = values[node]
        return [current[0] + child[0], current[1] + child[1]]
    
    child1, child2 = calculate(graph[node][0]), calculate(graph[node][1])
    return [(child1[0] + child2[0]) // 2, (child1[1] + child2[1]) // 2]

print(calculate('SHOVEL'))