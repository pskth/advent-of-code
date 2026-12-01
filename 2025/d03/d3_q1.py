import collections

with open("E:/Projects/advent_of_code_2025/d3/input.txt", 'r') as f:
    res = 0
    for line in f:
        pos = collections.defaultdict(list)
        line = line.strip()
        for i, num in enumerate(line):
            pos[num].append(i)
        #print(line)
        dig1 = max(pos)
        if len(pos[dig1]) > 1:
            res += int(dig1+dig1)
            #print(dig1+dig1)
        elif pos[dig1][0] < len(line) - 1:
            dig2 = max(line[pos[dig1][0]+1:])           
            res += int(dig1+dig2)
            #print(dig1+dig2)
        else:
            dig2 = max(line[:-1])
            res += int(dig2+dig1)
            #print(dig2+dig1)
        
    print(res)