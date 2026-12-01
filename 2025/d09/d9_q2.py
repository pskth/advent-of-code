with open("d9/d9_input.txt", "r") as file:
    points = []
    for line in file:
        points.append(list(map(int, line.strip().split(','))))
        ...