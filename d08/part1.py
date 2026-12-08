seed = ''
start = 0
length = 0
with open('input.txt', 'r') as f:
    seed, start, length = [line.rstrip().split(': ')[1] for line in f]

seed = list(seed)
start = int(start) - 1
length = int(length)
end = start + length

n = 1
while len(seed) < end:
    extension = [''] * n
    p = 0
    while p < n:
        extension[n - p - 1] = seed[n + p - 1]
        p += 1

    seed.extend(extension)

    n += 1

print(''.join(seed[start:end]))
