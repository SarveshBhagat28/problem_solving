t = int(input())
r = []

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()

    m = a[n // 2]
    c = sum(abs(x - m) for x in a)
    o = a[-1] - a[0]

    r.append(f"{c} {o}")

print("\n".join(r))