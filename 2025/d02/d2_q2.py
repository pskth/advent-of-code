with open("E:/Projects/advent_of_code_2025/d2/input.txt", 'r') as f:
    invalid_ranges = f.readlines()
    invalid_ranges = invalid_ranges[0].split(',')
    res = 0
    
    for invalid in invalid_ranges:
        start, end = invalid.split('-')
        #print(start,end)
        for cur in range(int(start), int(end) + 1):
            str_cur = str(cur).strip()
            #print(str_cur)
            l = len(str_cur)
            ans = set()
            #print("In ", cur, break_len)
            for break_len in range(1, l):
                seen = set()
                for i in range(0, l, break_len):
                    #print(str_cur[i:i+break_len])
                    seen.add(str_cur[i:i+break_len])
                    #print(seen)
                    if len(seen) == 2 or break_len == l:
                        #print(len(seen),break_len == l, cur)
                        break
                else:
                    #print(cur)
                    if cur not in ans:
                        res += cur
                        ans.add(cur)
                
    
    print(res)