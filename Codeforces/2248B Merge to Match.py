t = int(input())
o = []

for _ in range(t):
    n, m = map(int, input().split())
    a = sorted(map(int, input().split()))
    b = sorted(map(int, input().split()))

    if n < 2 * m:
        o.append("NO")
        continue

    l = r = 0
    ok = True

    for i, x in enumerate(b):
        while l < n and a[l] < x:
            l += 1

        while r < n and a[r] <= x:
            r += 1

        if l < i + 1 or n - r < m - i:
            ok = False
            break

    o.append("YES" if ok else "NO")

print("\n".join(o))