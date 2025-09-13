import matplotlib.pyplot as plt
import networkx as nx
from heapq import heappush, heappop
from fibonacci_heap_mod import Fibonacci_heap
from math import inf

class GraphAlgorithms:
    def __init__(self, edges, num_vertices):
        self.edges = edges
        self.num_vertices = num_vertices
        self.G = nx.DiGraph()
        for u, v, w in edges:
            self.G.add_edge(u, v, weight=w)

    def density(self):
        return self.G.number_of_edges() / (self.num_vertices * (self.num_vertices - 1))

    def bellman_ford(self, source):
        distance = {v: float(inf) for v in range(self.num_vertices)}
        parent = {v: None for v in range(self.num_vertices)}
        distance[source] = 0
        for _ in range(self.num_vertices - 1):
            for u, v, w in self.edges:
                if distance[u] + w < distance[v]:
                    distance[v] = distance[u] + w
                    parent[v] = u
        tree_edges = [(parent[v], v, self.G[parent[v]][v]['weight']) for v in range(self.num_vertices) if parent[v] is not None]
        T = nx.DiGraph()
        T.add_weighted_edges_from(tree_edges)
        return T, distance

    def dijkstra(self, source):
        distance = {v: float(inf) for v in range(self.num_vertices)}
        distance[source] = 0
        parent = {v: None for v in range(self.num_vertices)}
        density = self.density()

        if density < 0.6:
            heap = [(0, source)]
            while heap:
                d_u, u = heappop(heap)
                if d_u > distance[u]:
                    continue
                for v in self.G.neighbors(u):
                    w = self.G[u][v]['weight']
                    if distance[u] + w < distance[v]:
                        distance[v] = distance[u] + w
                        parent[v] = u
                        heappush(heap, (distance[v], v))
        else:
            fib_heap = Fibonacci_heap()
            nodes = {v: fib_heap.enqueue(v, distance[v]) for v in range(self.num_vertices)}
            while fib_heap:
                u_node = fib_heap.dequeue_min()
                u = u_node.value()
                for v in self.G.neighbors(u):
                    w = self.G[u][v]['weight']
                    if distance[u] + w < distance[v]:
                        distance[v] = distance[u] + w
                        parent[v] = u
                        fib_heap.decrease_key(nodes[v], distance[v])

        graph_ = nx.DiGraph()
        for u, v, w in self.edges:
            graph_.add_edge(u, v, weight=w)
        return graph_, distance

    def plot_graphs_bf(self, output_graph, dist):
        pos = nx.spring_layout(self.G, seed=42)
        plt.figure(figsize=(12,6))

        plt.subplot(1,2,1)
        nx.draw(self.G, pos, with_labels=True, node_color='lightblue', edge_color='black', node_size=500, arrowsize=20)
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels=nx.get_edge_attributes(self.G,'weight'))
        plt.title("Original Graph")

        plt.subplot(1,2,2)
        node_labels = {v: f"{dist[v]}" for v in output_graph.nodes()}
        nx.draw(output_graph, pos, with_labels=True, labels=node_labels, node_color='lightgreen', edge_color='black', node_size=500, arrowsize=20)
        nx.draw_networkx_edge_labels(output_graph, pos, edge_labels=nx.get_edge_attributes(output_graph,'weight'))
        plt.title("Bellman-Ford Output")
        plt.show()

    def plot_graphs_dj(self, output_graph, dist):
        pos = nx.spring_layout(self.G, seed=42)
        plt.figure(figsize=(12,6))

        plt.subplot(1,2,1)
        nx.draw(self.G, pos, with_labels=True, node_color='lightblue', edge_color='black', node_size=500, arrowsize=20)
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels=nx.get_edge_attributes(self.G,'weight'))
        plt.title("Original Graph")

        plt.subplot(1,2,2)
        node_labels = {v: f"{dist[v]}" for v in self.G.nodes()}
        nx.draw(output_graph, pos, with_labels=True, labels=node_labels, node_color='lightgreen', edge_color='black', node_size=500, arrowsize=20)
        nx.draw_networkx_edge_labels(output_graph, pos, edge_labels=nx.get_edge_attributes(output_graph,'weight'))
        plt.title("Dijkstra Output")
        plt.show()

    def run(self, source=0):
        print("Choose one:")
        print("1.Bellman-Ford ")
        print("2.Dijkstra")
        choice = input("(1 or 2): ").strip()
        if choice == '1':
            tree, dist = self.bellman_ford(source)
            self.plot_graphs_bf(tree, dist)
            return tree
        elif choice == '2':
            graph, dist = self.dijkstra(source)
            self.plot_graphs_dj(graph, dist)
            return graph, dist
        else:
            print("Invalid choice!!!")

edges = [
    (0, 1, 4),
    (0, 2, 1),
    (2, 1, 2),
    (1, 3, 1),
    (2, 3, 5),
    (3, 4, -1),
    (4, 0, 2)
]
alg = GraphAlgorithms(edges, 5)
output = alg.run(source=0)
