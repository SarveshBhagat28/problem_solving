def values():
    while True:
        try:
            for x in input().split():
                yield int(x)
        except EOFError:
            return


it = values()
t = next(it)
answer = []

for _ in range(t):
    n = next(it)
    a = [next(it) for _ in range(n)]

    p = 0
    q = 0
    possible = True

    for i in range(n):
        b = next(it)

        if not possible:
            continue

        e = b - a[i] if i % 2 == 0 else a[i] - b

        if i % 2 == 0:
            p = q + e

            if p < 0:
                possible = False
        else:
            q = p - e

            if q < 0:
                possible = False

    answer.append("YES" if possible else "NO")

print("\n".join(answer))