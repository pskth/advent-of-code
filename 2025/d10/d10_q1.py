with open("d10/d10_input.txt", 'r') as file:
    res = 0
    for line in file:
        line = line.strip()
        target, *choices, joltages = line.split()

        target = target[1:-1]
        tar = []
        for t in target:
            if t == '#': tar += [1]
            else: tar += [0]

        #print(tar)
                
        joltages = list(map(int, joltages[1:-1].split(',')))
        choices = [list(map(int,x[1:-1].split(','))) for x in choices]

        #print(target, choices, joltages)
        ans = float('inf')

        def bt(i, state, curCount):
            global ans
            # print(i, state, curCount)
            if state == tar:
                ans = min(ans, curCount)
                return
            if i >= len(choices):
                return
            
            if i+1 < len(choices):
                for j in choices[i+1]:
                    state[j] ^= 1
                bt(i+1, state, curCount + 1)
                for j in choices[i+1]:
                    state[j] ^= 1

            bt(i+1, state, curCount)
        
        bt(-1, [0]* len(tar), 0)
        # print(ans)
        res += ans
    
    print(f'{res=}')
