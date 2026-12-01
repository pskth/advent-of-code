with open("./d6/d6_input.txt", 'r') as f:
    nums = []
    operators = []
    for line in f:
        if line[0] in "*+":
            operators = line[:]
            break
        nums.append(line)

    breaks = set()
    i = 1
    while i < len(operators):
        if operators[i] != ' ':
            breaks.add(i - 1)
        i += 1

    operators = operators.split()
    # print(f'{operators=}')
    # print(f'{breaks=}')
    ptr = 0
    curNums = []
    num = ''
    res = 0
    for j in range(len(nums[0]) - 1):
        num = ''
        for i in range(len(nums)):
            if j in breaks:
                cur = 1 if operators[ptr] == '*' else 0
                for n in curNums:
                    cur = cur * n if operators[ptr] == '*' else cur + n
                res += cur
                    
                # print(f'{cur=}')
                ptr += 1
                break
            else:
                if nums[i][j] not in ' ':
                    # print(i,j, nums[i][j])
                    num += nums[i][j]
        # print(i,j)
        if j in breaks:
            curNums.clear()
            continue
        else:
            curNums.append(int(num))

    cur = 1 if operators[ptr] == '*' else 0
    for n in curNums:
        cur = cur * n if operators[ptr] == '*' else cur + n
    res += cur
    print(res)
    



            