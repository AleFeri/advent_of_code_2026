barcodes = []
with open('input.txt', 'r') as file:
    for line in file:
        barcodes.append(line.rstrip())

result = 0
for barcode in barcodes:
    len_barcode = len(barcode)
    k = 1
    while k < len_barcode:
        seed = ['?'] * (len_barcode - 1)

        p = 0
        found = True
        while p < len_barcode:
            s = p % k
            if barcode[p] != '?':
                if seed[s] == '?':
                    seed[s] = barcode[p]
                elif seed[s] != barcode[p]:
                    found = False
                    break

            p+=1

        if found:
            break

        k += 1

    result += k

print(result)