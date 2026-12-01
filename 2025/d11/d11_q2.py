from collections import defaultdict

with open("d11/d11_input.txt", 'r') as file:
    adj = defaultdict(list)
    for line in file:
        src, dst = line.strip().split(':')
        dst = dst.split()
        adj[src].extend(dst)

def count_paths(start, end, adj):
    memo = {}
    
    def dfs(node):
        if node == end:
            return 1
        if node in memo:
            return memo[node]
        
        count = 0
        for nei in adj[node]:
            count += dfs(nei)
        
        memo[node] = count
        return count
    
    return dfs(start)

paths_svr_to_dac = count_paths("svr", "dac", adj)
paths_dac_to_fft = count_paths("dac", "fft", adj)
paths_fft_to_out = count_paths("fft", "out", adj)

paths_svr_to_fft = count_paths("svr", "fft", adj)
paths_fft_to_dac = count_paths("fft", "dac", adj)
paths_dac_to_out = count_paths("dac", "out", adj)

route1 = paths_svr_to_dac * paths_dac_to_fft * paths_fft_to_out
route2 = paths_svr_to_fft * paths_fft_to_dac * paths_dac_to_out

print(route1 + route2)