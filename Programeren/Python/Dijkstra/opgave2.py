import math
import heapq
import time
import statistics

CGraph = {
    1: ("start", {2: 7, 3: 9, 6: 14}),
    2: ("", {1: 7, 3: 10, 4: 15}),
    3: ("", {1: 9, 2: 10, 4: 11, 6: 2}),
    4: ("", {2: 15, 3: 11, 5: 6}),
    5: ("goal", {4: 6, 6: 9}),
    6: ("", {1: 14, 3: 2, 5: 9}),
}


def dijkstra_Cgraph(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        dist, node = heapq.heappop(queue)
        if dist > distances[node]:
            continue
        for neighbor, weight in graph[node][1].items():
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(queue, (new_dist, neighbor))
    return distances

def dijkstra_Dgraph(graph_obj, start):
    graph = graph_obj.to_dict()
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        dist, node = heapq.heappop(queue)
        if dist > distances[node]:
            continue
        for neighbor, weight in graph[node][1].items():
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(queue, (new_dist, neighbor))
    return distances

class DGraph:
    def __init__(self):
        self.graph = {}

    def add_node(self, node_id, label=""):
        if node_id not in self.graph:
            self.graph[node_id] = (label, {})

    def add_edge(self, from_node, to_node, weight):
        if from_node not in self.graph:
            self.add_node(from_node)
        if to_node not in self.graph:
            self.add_node(to_node)
        self.graph[from_node][1][to_node] = weight

    def get_neighbors(self, node_id):
        return self.graph[node_id][1]

    def to_dict(self):
        return self.graph

class MatrixGraph:
    def __init__(self, size):
        self.size = size
        self.matrix = [[math.inf] * size for _ in range(size)]

    def add_edge(self, from_node, to_node, weight):
        self.matrix[from_node - 1][to_node - 1] = weight

    def get_neighbors(self, node):
        node_idx = node - 1
        return [(i + 1, self.matrix[node_idx][i])
                for i in range(self.size) if self.matrix[node_idx][i] != math.inf]

def dijkstra_matrix(graph, start):
    size = graph.size
    distances = [math.inf] * size
    distances[start - 1] = 0
    queue = [(0, start)]

    while queue:
        current_dist, current_node = heapq.heappop(queue)
        idx = current_node - 1
        if current_dist > distances[idx]:
            continue

        for neighbor, weight in graph.get_neighbors(current_node):
            new_dist = current_dist + weight
            if new_dist < distances[neighbor - 1]:
                distances[neighbor - 1] = new_dist
                heapq.heappush(queue, (new_dist, neighbor))

    # Terug converteren naar dictionary voor eerlijke vergelijking
    return {i + 1: d for i, d in enumerate(distances)}


def build_matrix_graph():
    g = MatrixGraph(6)
    g.add_edge(1, 2, 7)
    g.add_edge(1, 3, 9)
    g.add_edge(1, 6, 14)

    g.add_edge(2, 1, 7)
    g.add_edge(2, 3, 10)
    g.add_edge(2, 4, 15)

    g.add_edge(3, 1, 9)
    g.add_edge(3, 2, 10)
    g.add_edge(3, 4, 11)
    g.add_edge(3, 6, 2)

    g.add_edge(4, 2, 15)
    g.add_edge(4, 3, 11)
    g.add_edge(4, 5, 6)

    g.add_edge(5, 4, 6)
    g.add_edge(5, 6, 9)

    g.add_edge(6, 1, 14)
    g.add_edge(6, 3, 2)
    g.add_edge(6, 5, 9)

    return g

def benchmark(func, *args, runs=1000):
    times = []
    for _ in range(runs):
        start_time = time.perf_counter()
        func(*args)
        end_time = time.perf_counter()
        times.append(end_time - start_time)
    avg = sum(times) / runs
    std = statistics.stdev(times)
    return avg, std

# CGraph en DGraph uit eerdere code gebruiken
from copy import deepcopy

CGraph = {
    1: ("start", {2: 7, 3: 9, 6: 14}),
    2: ("", {1: 7, 3: 10, 4: 15}),
    3: ("", {1: 9, 2: 10, 4: 11, 6: 2}),
    4: ("", {2: 15, 3: 11, 5: 6}),
    5: ("goal", {4: 6, 6: 9}),
    6: ("", {1: 14, 3: 2, 5: 9}),
}

# DGraph constructor
def build_DGraph():
    g = DGraph()
    for node, (label, edges) in CGraph.items():
        g.add_node(node, label)
        for neighbor, weight in edges.items():
            g.add_edge(node, neighbor, weight)
    return g

# Uitvoeren van benchmarks
avg_c, std_c = benchmark(dijkstra_Cgraph, deepcopy(CGraph), 1)
avg_d, std_d = benchmark(dijkstra_Dgraph, build_DGraph(), 1)
avg_m, std_m = benchmark(dijkstra_matrix, build_matrix_graph(), 1)

# Resultaten
print("CGraph:")
print(f"  Gemiddelde: {avg_c * 1e6:.2f} μs")
print(f"  Std dev: {std_c * 1e6:.2f} μs")

print("DGraph:")
print(f"  Gemiddelde: {avg_d * 1e6:.2f} μs")
print(f"  Std dev: {std_d * 1e6:.2f} μs")

print("MatrixGraph:")
print(f"  Gemiddelde: {avg_m * 1e6:.2f} μs")
print(f"  Std dev: {std_m * 1e6:.2f} μs")

# Beste kiezen
best = min((avg_c, "CGraph"), (avg_d, "DGraph"), (avg_m, "MatrixGraph"))
print(f"\n✅ Snelste implementatie: {best[1]}")
