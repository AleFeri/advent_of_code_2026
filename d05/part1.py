from functools import cache

buttons = []
with open('input.txt', 'r') as file:
    buttons = [b[1:-1] for b in file.readline().rstrip().split(' ')]

result = set()

@cache
def calc(code: int, button: str)-> int:
    if button[0] == '*':
        code *= int(button[1])
    elif button[0] == '/':
        code = code // int(button[1])
    elif '->' in button:
        needle, target = int(button[0]), int(button[3])
        code = int(str(code).replace(str(needle), str(target)))
    elif button == 'oct':
        i = 0
        tmp = 0
        while code > 0:
            c = code % 8
            code = code // 8
            tmp += c * 10**i
            i += 1
        code = tmp
    elif button == 'bksp':
        code = code // 10
    else:
        code = code * 10 + int(button[0])

    return code

@cache
def rec(code: int, depth = 0):
    if depth == 3:
        return

    for button in buttons:
        r = calc(code, button)
        result.add(r)
        if r != code: rec(r, depth + 1)

rec(0)
print(sum(result))
