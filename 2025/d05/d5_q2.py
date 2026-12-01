with open("d5/input.txt", 'r') as f:
    ranges = []
    for line in f:
        if line == '\n':
            break
        ranges.append(list(map(int, line.strip().split('-'))))
    # print(queries)

    ranges.sort()

    res = 0
    prevEnd = 0
    for start, end in ranges:
        if end <= prevEnd:
            continue
        if start <= prevEnd:
            res += end - prevEnd
        else:
            res += end - start + 1
        prevEnd = end
        #print(start, end, res)
    print(res)
