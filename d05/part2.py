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

stack = [0]

while stack:
    code = stack.pop()

    for button in buttons:
        r = calc(code, button)

        if r < 10000:
            if r in result:
                continue
            result.add(r)
            stack.append(r)

print(sum(result))
