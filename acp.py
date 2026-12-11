
V = 4

graph = {
    0: [1, 2],
    1: [2, 3],
    2: [3],
    3: []
}

def count_paths_util(u, d, visited):
    if u == d:
        return 1

    visited[u] = True
    path_count = 0

    for vertex in graph[u]:
        if not visited[vertex]:
            path_count += count_paths_util(vertex, d, visited)

    visited[u] = False
    return path_count


def count_paths(s, d):
    visited = [False] * V
    return count_paths_util(s, d, visited)


source = 0
destination = 3

print("Total number of paths from", source, "to", destination, "=",
      count_paths(source, destination))