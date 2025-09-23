import sys
from heapq import heappush, heappop
from collections import deque

def dijkstra(graph, source): 
    dist = [sys.maxsize] * len(graph)
    dist[source] = 0
    heap = []
    heappush(heap, (0, source))
    path = {}
    path[0] = []
    while len(heap) > 0:
        w, u = heappop(heap)
        for v in graph[u]:
            if w + graph[u][v] < dist[v]:
                dist[v] = w + graph[u][v]
                heappush(heap, (dist[v], v))
                path[v] = path[u] + [u]
    return dist, path

def bfs(graph, start):
    """
    Performs Breadth-First Search starting from node 'start'.
    Returns a list of nodes in the order they were visited.
    """
    visited = set()
    queue = deque([start])  
    visited.add(start)
    result = []  

    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in graph.get(node, {}):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                
    return result
