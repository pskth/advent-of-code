with open("d5/input.txt", 'r') as f:
    ranges, queries = [], []
    flip = 0
    for line in f:
        if line == '\n':
            flip = 1
            continue
        if flip:
            queries.append(int(line.strip()))
        else:
            ranges.append(list(map(int, line.strip().split('-'))))
    # print(queries)
    queries.sort()
    ranges.sort()

    ptr = 0
    q_ptr = 0
    res = 0
    while q_ptr < len(queries) and ptr < len(ranges):
        if queries[q_ptr] < ranges[ptr][0]:
            q_ptr += 1
        elif queries[q_ptr] > ranges[ptr][1]:
            ptr += 1
        if q_ptr < len(queries) and ptr < len(ranges) and queries[q_ptr] >= ranges[ptr][0] and queries[q_ptr] <= ranges[ptr][1]:
            res += 1
            q_ptr += 1
    
    print(res)
