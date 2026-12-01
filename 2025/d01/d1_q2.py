import os
with open("E:/Projects/advent_of_code_2025/d1/d1_input.txt", 'r') as f:
    lines = f.readlines()
    pos = 50
    res = 0
    for line in lines:
        line.strip()
        shift = int(line[1:])
        
        for _ in range(shift):
            if line[0] == 'R':
                pos = (pos + 1) % 100
            else:
                pos = (pos - 1 + 100) % 100
            if pos == 0:
                res += 1

    print(res)