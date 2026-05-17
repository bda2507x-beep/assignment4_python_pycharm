from graph import Graph
from vertex import Vertex
import time
class Experiment:
    def run_traversals(self, g):
        s = time.perf_counter_ns(); g.bfs(0); e = time.perf_counter_ns()
        print('BFS time:', e-s)
        s = time.perf_counter_ns(); g.dfs(0); e = time.perf_counter_ns()
        print('DFS time:', e-s)
    def run_multiple_tests(self):
        for size in [10, 30, 100]:
            g = Graph()
            for i in range(size):
                g.add_vertex(Vertex(i))
            for i in range(size-1):
                g.add_edge(i, i+1)
                if i+2 < size:
                    g.add_edge(i, i+2)
            print('\nGraph size:', size)
            self.run_traversals(g)
