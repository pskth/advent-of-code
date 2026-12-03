with open("./input.txt", 'r') as f:
    s = f.readline().strip()
    d = {'r':1, 'o':2, 'y':3, 'g': 4, 'b': 5, 'v': 6}
    res = 0
    prev = 'r'
    for nxt in s:
        diff = d[nxt] - d[prev]
        if diff > 0:
            res += diff
            # print(diff)
        else:
            res += 6 + diff
            # print(6 + diff)
        prev = nxt
    print(res)

    f.close() 