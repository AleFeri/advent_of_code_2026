from collections import deque

maps = []
maps_sections = []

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

def find_path(matrix, y, x) -> int:
    queue = deque([(y, x, 0)])
    visited = {(y, x)}
    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    while queue:
        row, col, dist = queue.popleft()

        if matrix[row][col] == 'S':
            return dist

        for d in directions:
            rd, cd, dd = row+d[0], col+d[1], dist + 1
            if matrix[rd][cd] != '#' and (rd, cd) not in visited:
                queue.append((rd, cd, dd))
                visited.add((rd, cd))

    return -1

result = 1
for map_ in maps:
    robots = [i for i in range(len(map_[1])) if map_[1][i] == '@']
    paths = 0
    for r in robots:
        paths += find_path(map_, 1, r)
    result *= paths

print(result)
