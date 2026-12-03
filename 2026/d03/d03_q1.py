with open("./sample.txt", 'r') as f:
    arr = [line.strip() for line in f]

points = set()

for i in range(len(arr)):
    for j in range(len(arr[i])):
        if arr[i][j] == '#':
            points.add((i, j))

res = 0

for r, c1 in points:
    for c2 in range(c1 + 1, len(arr[0])):

        if (r, c2) not in points:
            continue

        d = c2 - c1

        if (r + d, c1) in points and (r + d, c2) in points:
            res += 1

print(res)