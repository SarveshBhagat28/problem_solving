import sys

input = sys.stdin.readline

t = int(input())
result = []

for _ in range(t):
    n = int(input())

    p = list(map(int, input().split()))

    parent = [0] * (n + 1)
    depth = [0] * (n + 1)

    for v in range(2, n + 1):
        parent[v] = p[v - 2]
        depth[v] = depth[parent[v]] + 1

    m = int(input())
    dams = list(map(int, input().split()))

    shallowest = min(dams, key=lambda v: depth[v])
    cameras = [v for v in dams if v != shallowest]

    result.append(str(len(cameras)) + " " + " ".join(map(str, cameras)))

print("\n".join(result))