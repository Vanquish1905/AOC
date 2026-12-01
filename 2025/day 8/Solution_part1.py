import sys

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.size[root_i] < self.size[root_j]:
                root_i, root_j = root_j, root_i
            self.parent[root_j] = root_i
            self.size[root_i] += self.size[root_j]
            return True
        return False

def parse_coordinates(filename):
    points = []
    with open(filename, 'r') as f:
        for line in f:
            try:
                x, y, z = map(int, line.strip().split(','))
                points.append((x, y, z))
            except ValueError:
                continue
    return points

def calculate_distance_squared(p1, p2):
    return (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2

def get_sorted_edges(points):
    edges = []
    N = len(points)
    for i in range(N):
        for j in range(i + 1, N):
            dist_sq = calculate_distance_squared(points[i], points[j])
            edges.append((dist_sq, i, j))
    edges.sort()
    return edges

def solve_junction_box_puzzle():
    points = parse_coordinates('input.txt')
    N = len(points)
    uf = UnionFind(N)
    edges = get_sorted_edges(points)

    num_edges_to_process = min(1000, len(edges))
    
    for i in range(num_edges_to_process):
        _, u, v = edges[i]
        uf.union(u, v)

    circuit_sizes = []
    for i in range(N):
        if uf.parent[i] == i:
            circuit_sizes.append(uf.size[i])

    circuit_sizes.sort(reverse=True)
    
    if len(circuit_sizes) < 3:
        return 0 
        
    result = circuit_sizes[0] * circuit_sizes[1] * circuit_sizes[2]
    print("-" * 60)
    print(f"Produkt der Größen der 3 größten Stromkreise: {result}")
    print("=" * 60)
    
    input("Drück Enter")

if __name__ == "__main__":
    solve_junction_box_puzzle()