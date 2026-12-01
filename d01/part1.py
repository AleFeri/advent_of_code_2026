if __name__ == '__main__':
    counter = {}
    with open('input.txt', encoding="utf-8") as f:
        for line in f:
            line = int(line.strip())
            counter[line] = counter.get(line, 0) + 1

    sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    print(sorted_counter[0][0]*sorted_counter[1][0]*sorted_counter[2][0])
