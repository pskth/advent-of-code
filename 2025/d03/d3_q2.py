with open("E:/Projects/advent_of_code_2025/d3/input.txt", 'r') as f:
    res = 0
    
    for line in f:
        line = line.strip()
        ans = ''
        
        def bt(i, cur):
            global ans
            if len(cur) == 12:
                ans = max(ans, cur)
                return
            if i >= len(line):
                return
            if len(line) - i < 12 - len(cur):
                return
            
            bt(i+1, cur + line[i])
            bt(i+1, cur)
        
        bt(0, '')
        res += int(ans)
        print(ans)
        
    print(res)