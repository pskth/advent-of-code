from itertools import combinations

with open("./input.txt", 'r') as f:
    arr = [line.strip() for line in f]

points = set()

for i in range(len(arr)):
    for j in range(len(arr[i])):
        if arr[i][j] == '#':
            points.add((i, j))

res = 0

for (x1, y1), (x2, y2) in combinations(points, 2):

    dx = x2 - x1
    dy = y2 - y1

    sx = x1 + x2
    sy = y1 + y2
    
    if (sx - dy) % 2 != 0 or (sy + dx) % 2 != 0:
        continue

    b = ((sx - dy) // 2, (sy + dx) // 2)
    d = ((sx + dy) // 2, (sy - dx) // 2)

    if b in points and d in points:
        res += 1

print(res // 2)