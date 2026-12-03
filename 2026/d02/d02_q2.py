import collections

with open("./input.txt", 'r') as f:
    s = f.readline().strip()
    d = {'r':1, 'o':2, 'y':3, 'g': 4, 'b': 5, 'v': 6}
    freq = collections.Counter(s)
    new_s = []
    for c in 'rvbgyo':
        if c in freq:
            new_s.append(c * freq[c])

    new_s = ''.join(new_s)

    res = 0
    prev = 'r'
    for nxt in new_s:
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