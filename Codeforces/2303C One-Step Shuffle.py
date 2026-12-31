tt = int(input())
ot = []

for _ in range(tt):
    nn = int(input())
    aa = list(map(int, input().split()))

    u = [10**30] * (nn + 1)
    v = [10**30] * (nn + 1)

    u[1] = 0

    if nn >= 2:
        dd = abs(aa[0] - aa[1])
        u[2] = dd
        v[2] = dd

    for ii in range(3, nn + 1):
        u[ii] = min(
            u[ii - 1] + abs(aa[ii - 2] - aa[ii - 1]),
            v[ii - 1] + abs(aa[ii - 3] - aa[ii - 1])
        )

        v[ii] = abs(aa[ii - 2] - aa[ii - 1]) + (
            u[ii - 2] + abs(aa[ii - 3] - aa[ii - 1])
        )

        if ii >= 4:
            v[ii] = min(
                v[ii],
                abs(aa[ii - 2] - aa[ii - 1]) +
                v[ii - 2] + abs(aa[ii - 4] - aa[ii - 1])
            )

    ot.append(str(min(u[nn], v[nn])))

print("\n".join(ot))