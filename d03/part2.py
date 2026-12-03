forest = []
with open('input.txt', 'r') as file:
    for line in file:
        forest.append(list(line.rstrip()))

n = len(forest)-1
m = len(forest[0])-1
diag = min(n, m) + 1

result = 0
for y in range(n):
    for x in range(m):
        for d in range(1, diag):
            yd, xd = y+d, x+d
            if yd > n or xd > m:
                break

            if forest[y][x] == "#" and forest[y][xd] == "#" and forest[yd][x] == "#" and forest[yd][xd] == "#":
                result += 1

            for r in range(1, d):
                if forest[y][x+r] == '#' and forest[y+r][xd] == "#" and forest[yd][xd-r] == "#" and forest[yd-r][x] == "#":
                    result += 1

print(result)
