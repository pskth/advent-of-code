with open('d7/d7_input.txt', 'r') as f:
    lines = f.read().strip().split('\n')

grid = [list(line) for line in lines]
rows = len(grid)
cols = len(grid[0])

start_col = -1
for c in range(cols):
    if grid[0][c] == 'S':
        start_col = c
        break

current = {(0, start_col): 1}
total_exited = 0

for _ in range(rows):
    next_positions = {}
    
    for (row, col), count in current.items():
        next_row = row + 1
        
        if next_row >= rows:
            total_exited += count
            continue
        
        if grid[next_row][col] == '^':
            if col - 1 >= 0:
                key = (next_row, col - 1)
                next_positions[key] = next_positions.get(key, 0) + count
            if col + 1 < cols:
                key = (next_row, col + 1)
                next_positions[key] = next_positions.get(key, 0) + count
        else:
            key = (next_row, col)
            next_positions[key] = next_positions.get(key, 0) + count
    
    current = next_positions

print(total_exited)