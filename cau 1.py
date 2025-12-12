from collections import deque

def bfs(start, adj):
    n = len(adj)
    dist = [-1] * n
    dist[start] = 0
    q = deque([start])

    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                q.append(v)

    farthest = max(range(n), key=lambda x: dist[x])
    return farthest, dist


def find_tree_centers(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)

    if n == 1:
        return [0]

    A, _ = bfs(0, adj)

    B, distA = bfs(A, adj)

    _, distB = bfs(B, adj)

    diameter = distA[B]

    centers = []
    for i in range(n):
        if distA[i] + distB[i] == diameter and abs(distA[i]-distB[i]) <= 1:
            centers.append(i)

    return sorted(centers)


# ----------------------------
# TEST CASES
# ----------------------------

test_cases = [
    # Test case 1: Cây star (1 trung tâm)
    """6
0 1
0 2
0 3
0 4
0 5
""",
    # Test case 2: Đường thẳng (2 trung tâm)
    """6
0 1
1 2
2 3
3 4
4 5
""",
    # Test case 3: Cây bất kỳ (1 trung tâm)
    """5
0 1
1 2
1 3
3 4
"""
]

for idx, input_data in enumerate(test_cases, 1):
    lines = input_data.strip().split("\n")
    n = int(lines[0])
    edges = [tuple(map(int, line.split())) for line in lines[1:]]
    centers = find_tree_centers(n, edges)
    print(f"--- Test Case {idx} ---")
    print("Input:")
    print(input_data.strip())
    print("Output (các cụm server tối ưu):")
    for c in centers:
        print(c)
    print()
