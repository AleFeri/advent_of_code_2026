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
        if forest[y][x] != '#':
            continue

        for d in range(1, diag):
            yd, xd = y+d, x+d
            if yd > n or xd > m:
                break

            if forest[yd][xd] == "#" and forest[y][xd] == "#" and forest[yd][x] == "#":
                result += 1

print(result)
