graph = {}

with open('input.txt', 'r') as file:
    for line in file:
        vertex, neighbors = line.rstrip().split('-')
        neighbors = neighbors.split(',')
        graph[vertex] = graph.get(vertex, set()) | set(neighbors)
        for n in neighbors:
            graph[n] = graph.get(n, set()) | {vertex}

corner1 = ''

for vertex, edges in graph.items():
    if len(edges) == 2:
        corner1 = vertex
        break

seen = set()
next = {corner1}
diagonal = []

while next:
    if len(next) == 1:
        current = next.pop()
        diagonal.append(current)
        seen.add(current)
        next = graph[current].copy() - seen
    else:
        left, right = next.pop(), next.pop()
        seen.add(left)
        seen.add(right)
        next = (graph[left].copy() & graph[right].copy()) - seen

print(diagonal[len(diagonal)//2])
