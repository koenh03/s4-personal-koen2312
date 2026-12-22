from matplotlib import pyplot as plt
import numpy as np
import time
import statistics

import heapq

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

def build_DGraph():
    g = DGraph()
    g.add_node(1, "start")
    g.add_edge(1, 2, 7)
    g.add_edge(1, 3, 9)
    g.add_edge(1, 6, 14)

    g.add_node(2)
    g.add_edge(2, 1, 7)
    g.add_edge(2, 3, 10)
    g.add_edge(2, 4, 15)

    g.add_node(3)
    g.add_edge(3, 1, 9)
    g.add_edge(3, 2, 10)
    g.add_edge(3, 4, 11)
    g.add_edge(3, 6, 2)

    g.add_node(4)
    g.add_edge(4, 2, 15)
    g.add_edge(4, 3, 11)
    g.add_edge(4, 5, 6)

    g.add_node(5, "goal")
    g.add_edge(5, 4, 6)
    g.add_edge(5, 6, 9)

    g.add_node(6)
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
    avg_time = sum(times) / runs
    std_dev = statistics.stdev(times)
    return avg_time, std_dev


# Benchmark beide varianten
avg_c, std_c = benchmark(dijkstra_Cgraph, CGraph, 1)
dgraph_instance = build_DGraph()
avg_d, std_d = benchmark(dijkstra_Dgraph, dgraph_instance, 1)

# Resultaten printen
print("CGraph Dijkstra:")
print(f"Gemiddelde tijd: {avg_c*1e6:.2f} μs")
print(f"Standaardafwijking: {std_c*1e6:.2f} μs\n")

print("DGraph Dijkstra:")
print(f"Gemiddelde tijd: {avg_d*1e6:.2f} μs")
print(f"Standaardafwijking: {std_d*1e6:.2f} μs\n")

if avg_c < avg_d:
    print("✅ CGraph is sneller in deze test.")
else:
    print("✅ DGraph is sneller in deze test.")
