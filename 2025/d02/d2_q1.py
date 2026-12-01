with open("E:/Projects/advent_of_code_2025/d2/input.txt", 'r') as f:
    invalid_ranges = f.readlines()
    invalid_ranges = invalid_ranges[0].split(',')
    res = 0
    
    for invalid in invalid_ranges:
        start, end = invalid.split('-')
        #print(start,end)
        for cur in range(int(start), int(end) + 1):
            #print(cur)
            str_cur = str(cur)
            l = len(str_cur)
            #print(str_cur[:l//2], str_cur[l//2:], )
            if l&1 == 0 and str_cur[:l//2] == str_cur[l//2:]:
                res += cur
    
    print(res)