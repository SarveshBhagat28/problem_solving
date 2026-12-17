tt = int(input())
oo = []

for _ in range(tt):
    nn, cc = map(int, input().split())
    aa = sorted(map(int, input().split()))

    sm = sum(aa) - nn * cc
    an = sm
    gg = 0

    for ii in range(nn // 2):
        gg += cc - aa[ii]
        an = max(an, sm + gg)

    oo.append(str(an))

print("\n".join(oo))