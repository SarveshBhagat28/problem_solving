def ints():
    while True:
        try:
            for x in input().split():
                yield int(x)
        except EOFError:
            return


it = ints()
t = next(it)
ans = []

for _ in range(t):
    n = next(it)
    k = next(it)

    count = [0] * (n + 1)

    for _ in range(n):
        count[next(it)] += 1

    limit = 2 * k

    for i in range(n + 1):
        if count[i] < limit:
            ans.append("YES" if count[i] == limit - 1 else "NO")
            break

print("\n".join(ans))