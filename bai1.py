import sys
from collections import deque, defaultdict

def bfs_farthest(start, graph):
    visited = {start}
    parent = {start: None}
    q = deque([start])
    farthest = start

    while q:
        u = q.popleft()
        farthest = u
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                parent[v] = u
                q.append(v)
    return farthest, parent

def find_optimal_server(n, edges):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    
    print("\n📊 Đồ thị kết nối:")
    for node in sorted(graph.keys()):
        print(f"   Server {node} -> {sorted(graph[node])}")
    
    print("\n🔍 Tìm đường kính của cây (thuật toán 2 BFS):")
    
    A, _ = bfs_farthest(0, graph)
    print(f"   Đầu thứ nhất: {A}")
    
    B, parent = bfs_farthest(A, graph)
    print(f"   Đầu thứ hai: {B}")

    path = []
    cur = B
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    
    print(f"   Đường kính: {' -> '.join(map(str, path))}")
    print(f"   Độ dài: {len(path) - 1}")

    L = len(path)
    if L % 2 == 1:
        best_server = path[L // 2]
    else:
        best_server = min(path[L // 2 - 1], path[L // 2])
    
    visited = {best_server}
    queue = deque([(best_server, 0)])
    min_dist = 0
    
    while queue:
        node, dist = queue.popleft()
        min_dist += dist
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    
    print(f"\n   Server tối ưu: {best_server}")
    print(f"   Tổng khoảng cách: {min_dist}")
    
    return best_server, min_dist, graph

def find_clusters(root, graph, n):
    clusters = []
    
    for neighbor in sorted(graph[root]):
        cluster = []
        visited = {root}
        queue = deque([neighbor])
        visited.add(neighbor)
        
        while queue:
            node = queue.popleft()
            cluster.append(node)
            
            for next_node in graph[node]:
                if next_node not in visited:
                    visited.add(next_node)
                    queue.append(next_node)
        
        clusters.append(sorted(cluster))
    
    return clusters

print("=" * 50)
print("🖥️  TÌM CỤM SERVER TRUNG TÂM TỐI ƯU")
print("=" * 50)

n = int(input("\nNhập số lượng server (N): "))
print(f"\nNhập {n-1} cặp kết nối (a b):")
edges = []
for i in range(n - 1):
    a, b = map(int, input(f"  Kết nối {i+1}: ").split())
    edges.append((a, b))

best_server, min_dist, graph = find_optimal_server(n, edges)

print("\n" + "=" * 50)
print("✅ KẾT QUẢ:")
print("=" * 50)
print(f"🎯 Server trung tâm tối ưu: {best_server}")
print(f"📏 Tổng khoảng cách nhỏ nhất: {min_dist}")
print("\n📦 Các cụm server:")

clusters = find_clusters(best_server, graph, n)
for cluster in clusters:
    print(' '.join(map(str, cluster)))

print("=" * 50)