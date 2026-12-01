with open("./d6/d6_input.txt", 'r') as f:
    nums = []
    operators = []
    for line in f:
        if line[0] in "*+":
            line = line.strip().split()
            operators = line[:]
            break
        line = list(map(int, line.strip().split()))
        nums.append(line)
    
    # print(nums, operators)
    res = 0
    for j in range(len(nums[0])):
        cur = 1 if operators[j] == '*' else 0
        for i in range(len(nums)):
            if operators[j] == '*':
                cur *= nums[i][j]
            else:
                cur += nums[i][j]
        res += cur
    
    print(res)