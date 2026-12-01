import collections, heapq

with open("./input.txt", 'r') as f:
    freq = collections.defaultdict(int)
    for line in f:
        line = line.strip()
        freq[line] += 1
        # print(line, freq)

    pairs = [(val, key) for key, val in freq.items()]
    heapq._heapify_max(pairs)

    res = 1

    for _ in range(3):
        res *= int(heapq._heappop_max(pairs)[1])

    print(res)
    f.close()