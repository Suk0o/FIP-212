# Task 1
g = {
    'P': {'D', 'DB'},      # P 是 D 和 DB 的先修
    'D': {'A', 'OS'},
    'A': {'N'},
    'DB': set(),
    'OS': {'N'},
    'N': set(),
}
# Task 2
friends = {
    'A': {'B', 'C', 'E'},
    'B': {'A', 'D', 'F'},
    'C': {'A', 'D', 'G'},
    'D': {'B', 'C', 'H'},
    'E': {'A', 'F'},
    'F': {'B', 'E', 'H'},
    'G': {'C', 'H'},
    'H': {'D', 'F', 'G'},
}
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([(start, 0)])
    order = []
    while queue:
        u, d = queue.popleft()
        order.append((u, d))
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append((v, d + 1))
    return order
# Task 3
network = {
    'A': {'B', 'C'},
    'B': {'A', 'C', 'D'},
    'C': {'A', 'B'},
    'D': {'B'},
    'E': {'F', 'G'},
    'F': {'E'},
    'G': {'E', 'H'},
    'H': {'G'},
    'I': {'J'},
    'J': {'I'},
    'K': set(),
}
def count_components(graph):
    visited = set()
    count = 0
    for u in graph:
        if u not in visited:
            stack = [u]
            while stack:
                x = stack.pop()
                if x in visited:
                    continue
                visited.add(x)
                stack.extend(graph[x])
            count += 1
    return count
def second_degree(graph, u):
    first_degree = graph[u]
    second_degree = set()
    for v in first_degree:
        second_degree.update(graph[v])
    return second_degree
# Task 4
import heapq

def prim(graph, start):
    if start not in graph:
        raise ValueError("start must be a node in graph")

    visited = {start}
    edges = []
    mst = []
    sequence = 0
    total_distance = 0

    for neighbor, distance in graph[start].items():
        heapq.heappush(edges, (distance, sequence, start, neighbor))
        sequence += 1

    while edges and len(visited) < len(graph):
        distance, _, source, node = heapq.heappop(edges)
        if node in visited:
            continue

        visited.add(node)
        mst.append((source, node, distance))
        total_distance += distance
        for neighbor, edge_distance in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(edges, (edge_distance, sequence, node, neighbor))
                sequence += 1

    if len(visited) != len(graph):
        raise ValueError("graph must be connected")

    return mst, total_distance
graph = {
    'A': {'B': 4, 'C': 2, 'D': 6},
    'B': {'A': 4, 'C': 3, 'E': 5},
    'C': {'A': 2, 'B': 3, 'D': 1, 'F': 8},
    'D': {'A': 6, 'C': 1, 'E': 4, 'F': 7},
    'E': {'B': 5, 'D': 4, 'F': 6},
    'F': {'C': 8, 'D': 7, 'E': 6},
}
mst, total = prim(graph, 'A')
print(mst)     # 应该是 5 条边
print(total)   # 应该是多少？
graph1 = {
    'S': {'A': 2, 'B': 6},
    'A': {'S': 2, 'B': 3, 'C': 4, 'D': 9},
    'B': {'S': 6, 'A': 3, 'C': 1, 'E': 7},
    'C': {'A': 4, 'B': 1, 'D': 2, 'E': 5},
    'D': {'A': 9, 'C': 2, 'T': 3},
    'E': {'B': 7, 'C': 5, 'T': 2},
    'T': {'D': 3, 'E': 2},
}
mst, total = prim(graph, 'A')
print(mst)     # 应该是 5 条边
print(total)   # 应该是多少？
# Task 5
def dijkstra(graph, start):
    if start not in graph:
        raise ValueError("start must be a node in graph")

    dist = {node: float("inf") for node in graph}
    parent = {node: None for node in graph}
    dist[start] = 0
    finalized = set()
    queue = [(0, start)]

    while queue:
        distance, u = heapq.heappop(queue)
        if u in finalized:
            continue  # Lazy deletion: ignore vertices already finalized.
        finalized.add(u)

        for v, weight in graph[u].items():
            if distance + weight < dist[v]:  # Relaxation: improve a shorter path.
                dist[v] = distance + weight
                parent[v] = u
                heapq.heappush(queue, (dist[v], v))

    return dist, parent
dist, parent = dijkstra(graph1, 'S')   # AI 生成
print(dist['T'])                      # 应该和手算一致

# 验证 1：parent 链走回起点
path, cur = [], 'T'
while cur is not None:
    path.append(cur)
    cur = parent[cur]
print(path[::-1])

# 验证 2：最优性三角检验
ok = all(dist[v] <= dist[u] + w
         for u in graph1 for v, w in graph1[u].items())
print("Optimal?", ok)