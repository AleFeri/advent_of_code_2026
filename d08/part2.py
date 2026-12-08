from math import isqrt


def character_at(seed, index):
    seed_length = len(seed)
    while index >= seed_length:
        appended_index = index - seed_length
        n = (isqrt(8 * appended_index + 1) + 1) // 2
        offset = appended_index - n * (n - 1) // 2
        index = 2 * n - 2 - offset
    return seed[index]


with open('input.txt', 'r') as f:
    seed, start, password_length = [line.rstrip().split(': ')[1] for line in f]

start = 100000000000000 + int(start) - 1
end = start + int(password_length)
print(''.join(character_at(seed, index) for index in range(start, end)))
