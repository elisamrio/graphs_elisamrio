from graphs_elisamrio import sp

test_graph = {
    0: {1: 1, 2: 1},
    1: {0: 1, 3: 1},
    2: {0: 1, 3: 1},
    3: {1: 1, 2: 1}
}

print("BFS starting from node 0:")
result = sp.bfs(test_graph, 0)
print(result)
