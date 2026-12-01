with open("E:/Projects/advent_of_code_2025/d4/input.txt", 'r') as f:
    mat = []
    for line in f:
        mat.append(list(line.strip()))
    
    def calc(mat):
        res = 0
        change = []
        for i in range(len(mat)):
            for j in range(len(mat[0])):
                cur = 0
                if mat[i][j] != '@':
                    continue
                if i - 1 >= 0 and j - 1 >= 0 and mat[i-1][j-1] == '@':
                    cur += 1
                if i - 1 >= 0 and j >= 0 and mat[i-1][j] == '@':
                    cur += 1
                if i - 1 >= 0 and j + 1 < len(mat[0]) and mat[i-1][j+1] == '@':
                    cur += 1
                if i >= 0 and j - 1 >= 0 and mat[i][j-1] == '@':
                    cur += 1
                if i >= 0 and j + 1 < len(mat[0]) and mat[i][j+1] == '@':
                    cur += 1
                if i + 1 < len(mat) and j - 1 >= 0 and mat[i+1][j-1] == '@':
                    cur += 1
                if i + 1 < len(mat) and j >= 0 and mat[i+1][j] == '@':
                    cur += 1
                if i + 1 < len(mat) and j + 1 < len(mat[0]) and mat[i+1][j+1] == '@':
                    cur += 1
                
                if cur < 4:
                    #print(i,j)
                    change.append((i,j))
                    res += 1
        
        for i,j in change:
            mat[i][j] = '.'
        
        
        if res == 0:
            return 0

        return res + calc(mat)
    
    print(calc(mat))
    

                
                    