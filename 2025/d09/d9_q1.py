with open("d9/d9_input.txt", "r") as file:
    points = []
    for line in file:
        points.append(list(map(int, line.strip().split(','))))

    maxArea = 0

    for p1 in points:
        for p2 in points:
            curArea = abs(p1[0] - p2[0] + 1) * abs(p1[1] - p2[1] + 1)
            # print(curArea, p1, p2)
            maxArea = max(maxArea, curArea)

    print(maxArea)