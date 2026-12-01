with open("./d6/d6_mock.txt", 'r') as f:
    lines = f.readlines()
    for line in lines:
        line.replace('\n', '\n\n')
    print(''.join(lines))