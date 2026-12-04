V = 4
inf = 99999

def floyd_warshall(graph):
    dist = [row[:] for row in graph]

    for k in range(V):
        for i in range(V):
            for j in range(V):
                dist[i][j] = min(dist[i][j], dist[i][k]+dist[k][j])

    printSolution(dist)

def printSolution(dist):
    print("Shortest distance between every pair of vertices")
    for i in range(V):
        for j in range(V):
            if dist[i][j] == inf:
                print("\t INF",end = " ")
            else:
                print("\t", dist[i][j] , end = " ")
        print(" ")

graph = [[0,5,inf,10],
         [inf,0,3,inf],
         [inf,inf,0,1],
         [inf,inf,inf,0]]
floyd_warshall(graph)