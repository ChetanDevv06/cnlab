print("DISTANCE VECTOR ROUTING")

n = int(input("Enter number of nodes: "))

print("Enter adjacency matrix (0 for no link):")
cost = []

for i in range(n):
    cost.append(list(map(int, input().split())))

for src in range(n):
    dist = [999] * n
    parent = [-1] * n

    dist[src] = 0

    for k in range(n - 1):
        for i in range(n):
            for j in range(n):
                if cost[i][j] != 0:
                    if dist[i] + cost[i][j] < dist[j]:
                        dist[j] = dist[i] + cost[i][j]
                        parent[j] = i

    print("\nRouting Table for Node", src + 1)
    print("Destination  Cost  Next Hop")

    for j in range(n):
        if j == src:
            print(j+1, "          0     -")
        elif dist[j] == 999:
            print(j+1, "       Unreachable")
        else:
            next_hop = j

            while parent[next_hop] != src and parent[next_hop] != -1:
                next_hop = parent[next_hop]

            print(j+1, "         ", dist[j], "   ", next_hop+1)