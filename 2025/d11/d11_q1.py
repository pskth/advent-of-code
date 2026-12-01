from collections import defaultdict
with open("d11/d11_input.txt", 'r') as file:
    adj = defaultdict(list)
    res = 0
    for line in file:
        src,dst = line.strip().split(':')
        dst = dst.split()
        adj[src].extend(dst)
        
    #visited = defaultdict(False)
    def dfs(at):
        global res
        #if visited[at]:
        if at == "out":
            res += 1
            return
        
        # visited[at] = True
        for nei in adj[at]:
            dfs(nei)
    
    dfs("you")
    print(res)
        