with open("input.txt", "r") as f:
    program = f.read()

path = "rvbgyo"
len_path = 6
paths = {
    'r': {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5},
    'o': {'r': 5, 'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4},
    'y': {'r': 4, 'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3},
    'g': {'r': 3, 'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2},
    'b': {'r': 2, 'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1},
    'v': {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
}

counter = {}
for i in range(len(program)):
    counter[program[i]] = counter.get(program[i], 0) + 1


result = 0
previous = "r"

for c in path:
    count = counter.get(c, 0)
    if count == 0:
        continue
    result += paths[previous][c] + (count - 1) * len_path
    previous = c

print(result)
