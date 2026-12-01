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
    
    def get_component_sizes(self):
        components = {}
        for i in range(len(self.parent)):
            root = self.find(i)
            components[root] = components.get(root, 0) + 1
        return sorted(components.values(), reverse=True)


def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)


def solve(input_text, num_attempts=1000):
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
    
    # Connect boxes
    uf = UnionFind(n)
    attempts = 0
    
    for dist, i, j in edges:
        if attempts >= num_attempts:
            break
        attempts += 1
        uf.union(i, j)
    
    # Get circuit sizes
    sizes = uf.get_component_sizes()
    
    # Multiply three largest
    result = sizes[0] * sizes[1] * sizes[2]
    
    return result, sizes


if __name__ == "__main__":
    # Read input
    with open('d8/d8_input.txt', 'r') as f:
        input_text = f.read()
    
    answer, sizes = solve(input_text, 1000)
    
    print(f"Top 3 circuit sizes: {sizes[0]}, {sizes[1]}, {sizes[2]}")
    print(f"Answer: {answer}")