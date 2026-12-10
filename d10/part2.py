from collections import deque
from heapq import heappop, heappush

maps = []

with open('input.txt', 'r') as f:
    map_ = []
    map_sections = []
    for l in f:
        l = l.rstrip()
        if l:
            map_.append(list(l))
        else:
            maps.append(map_)
            map_=[]
    if map_:
        maps.append(map_)

directions = [(-1,0), (1,0), (0,-1), (0,1)]


def find_dist(map_):
    distances = {}
    queue = deque()
    for y, row in enumerate(map_):
        for x, cell in enumerate(row):
            if cell == 'S':
                distances[(y, x)] = 0
                queue.append((y, x))

    while queue:
        y, x = queue.popleft()
        for dy, dx in directions:
            yd, xd = y + dy, x + dx
            if map_[yd][xd] != '#' and (yd, xd) not in distances:
                distances[(yd, xd)] = distances[(y, x)] + 1
                queue.append((yd, xd))

    return distances


result = 1
for map_ in maps:
    s0 = tuple((1, i) for i in range(len(map_[1])) if map_[1][i] == '@')
    distances = find_dist(map_)

    proximity = max(distances[p] for p in s0)
    states = {s0: 0}
    queue = [(proximity, proximity, s0)]

    while queue:
        priority, proximity, s_c = heappop(queue)
        depth = priority - proximity

        if depth != states[s_c]:
            continue

        if proximity == 0:
            break

        next_depth = depth + 1
        for dy, dx in directions:
            s_c_d = []
            for y, x in s_c:
                yd, xd = y + dy, x + dx
                if map_[yd][xd] != '#':
                    y, x = yd, xd
                s_c_d.append((y,x))
    
            next_s = tuple(s_c_d)            
            if next_s in states and states[next_s] <= next_depth:
                continue
            
            proximity = max(distances[p] for p in next_s)
            states[next_s] = next_depth
            heappush(queue, (next_depth + proximity, proximity, next_s))

    result *= depth

print(result)