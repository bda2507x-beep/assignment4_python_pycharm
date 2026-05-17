from collections import deque
class Graph:
    def __init__(self):
        self.adj = {}
    def add_vertex(self, v):
        self.adj[v.get_id()] = []
    def add_edge(self, a, b):
        self.adj[a].append(b)
    def print_graph(self):
        for k, v in self.adj.items():
            print(k, '->', v)
    def bfs(self, start):
        vis = set([start]); q = deque([start])
        while q:
            cur = q.popleft(); print(cur, end=' ')
            for n in self.adj[cur]:
                if n not in vis:
                    vis.add(n); q.append(n)
        print()
    def dfs(self, start):
        vis = set()
        self._dfs(start, vis); print()
    def _dfs(self, v, vis):
        vis.add(v); print(v, end=' ')
        for n in self.adj[v]:
            if n not in vis:
                self._dfs(n, vis)
