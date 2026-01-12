import sys

sys.setrecursionlimit(10000)

class LongestPathFinder:
    def __init__(self):
        self.adj = {}
        self.max_distance = -1.0
        self.best_path = []

    def load_data(self):
        for line in sys.stdin:
            line = line.strip()
            if not line: continue
            try:
                parts = [p.strip() for p in line.split(',')]
                u, v, d = int(parts[0]), int(parts[1]), float(parts[2])
                
                for start, end in [(u, v), (v, u)]:
                    if start not in self.adj: self.adj[start] = []
                    self.adj[start].append((end, d))
            except (ValueError, IndexError):
                continue

    def dfs(self, current_node, current_path, current_dist, visited):
        if current_dist > self.max_distance:
            self.max_distance = current_dist
            self.best_path = list(current_path)

        if current_node in self.adj:
            for neighbor, weight in self.adj[current_node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    current_path.append(neighbor)
                    self.dfs(neighbor, current_path, current_dist + weight, visited)
                    current_path.pop()
                    visited.remove(neighbor)

    def solve(self):
        self.load_data()
        for start_node in list(self.adj.keys()):
            self.dfs(start_node, [start_node], 0.0, {start_node})
        
        for node_id in self.best_path:
            print(node_id, end='\r\n')

if __name__ == "__main__":
    finder = LongestPathFinder()
    finder.solve()