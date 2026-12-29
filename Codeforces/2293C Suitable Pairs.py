tt = int(input())
out = []

for _ in range(tt):
    nn = int(input())
    ar = list(map(int, input().split()))

    ps = {}
    pt = {}
    lf = 0
    an = 0

    for ii, vv in enumerate(ar):
        if vv not in ps:
            ps[vv] = []
            pt[vv] = 0

        ls = ps[vv]
        pp = pt[vv]
        lm = lf - 1

        while pp < len(ls) and ls[pp] < lm:
            pp += 1

        pt[vv] = pp
        an += len(ls) - pp

        if ls and ls[-1] >= lf:
            lf = ls[-1] + 1

        ls.append(ii)

    out.append(str(an))

print("\n".join(out))