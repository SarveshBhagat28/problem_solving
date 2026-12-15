tt = int(input())
rs = []

for _ in range(tt):
    nn = int(input())
    aa = list(map(int, input().split()))

    cc = []
    ll = []

    for vv in aa:
        if not cc or cc[-1] != vv:
            cc.append(vv)
            ll.append(1)
        else:
            ll[-1] += 1

    mm = len(cc)
    an = mm

    for ii in range(mm):
        for jj in (ii + 1, ii + 2):
            if jj >= mm or cc[ii] == cc[jj]:
                continue

            lp = [(ii, cc[ii - 1] if ii else 0)]
            rp = [(mm - jj - 1, cc[jj + 1] if jj + 1 < mm else 0)]

            if ll[ii] > 1:
                lp.append((ii + 1, cc[ii]))

            if ll[jj] > 1:
                rp.append((mm - jj, cc[jj]))

            for pp, pv in lp:
                for qq, qv in rp:
                    vv = pp + qq + 2
                    vv -= pv == cc[jj]
                    vv -= qv == cc[ii]
                    an = max(an, vv)

    rs.append(str(an))

print("\n".join(rs))