t = int(input())
r = []

for _ in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))

    def ok(k):
        if k == 0:
            return False

        c = 0
        e = -1

        for i in range(n):
            z = (i == 0 or a[i] - a[i - 1] > k) and \
                (i == n - 1 or a[i + 1] - a[i] > k)

            if z and a[i] > e:
                c += 1
                if c > x:
                    return False
                e = a[i] + 2 * k

        return True

    l, h = 1, 10**9

    while l < h:
        m = (l + h) // 2

        if ok(m):
            h = m
        else:
            l = m + 1

    r.append(str(l))

print("\n".join(r))