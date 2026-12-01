import math

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True
    
    def get_num_components(self):
        roots = set()
        for i in range(len(self.parent)):
            roots.add(self.find(i))
        return len(roots)


def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)


def solve(input_text):
    lines = input_text.strip().split('\n')
    boxes = []
    for line in lines:
        x, y, z = map(int, line.split(','))
        boxes.append((x, y, z))
    
    n = len(boxes)
    
    # Calculate all pairwise distances
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            dist = distance(boxes[i], boxes[j])
            edges.append((dist, i, j))
    
    # Sort by distance
    edges.sort()
    
    # Connect boxes until all in one circuit
    uf = UnionFind(n)
    
    for dist, i, j in edges:
        if uf.union(i, j):
            # Check if all in one circuit
            if uf.get_num_components() == 1:
                # This was the last connection needed
                x1 = boxes[i][0]
                x2 = boxes[j][0]
                print(f"Last connection: {boxes[i]} <-> {boxes[j]}")
                print(f"X coordinates: {x1} * {x2}")
                print(f"Answer: {x1 * x2}")
                return x1 * x2
    
    return None


if __name__ == "__main__":
    with open('d8/d8_input.txt', 'r') as f:
        input_text = f.read()
    
    solve(input_text)