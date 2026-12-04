barcode = ""
with open('input.txt', 'r') as file:
    for line in file:
        barcode += line.rstrip()

len_barcode = len(barcode)
result = 1
while result < len_barcode:
    seed = ['?'] * (len_barcode - 1)

    p = 0
    found = True
    while p < len_barcode:
        s = p % result
        if barcode[p] != '?':
            if seed[s] == '?':
                seed[s] = barcode[p]
            elif seed[s] != barcode[p]:
                found = False
                break

        p+=1

    if found:
        break

    result += 1

print(result)