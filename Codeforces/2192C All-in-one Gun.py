tt = int(input())
out = []

for cs in range(tt):
    nn, hh, kk = map(int, input().split())
    aa = list(map(int, input().split()))

    ss = sum(aa)
    lm = nn + kk

    pr = [0] * (nn + 1)
    mn = [10 ** 30] * (nn + 1)

    for pp in range(nn):
        pr[pp + 1] = pr[pp] + aa[pp]
        mn[pp + 1] = min(mn[pp], aa[pp])

    sf = [-10 ** 30] * (nn + 1)

    for pp in range(nn - 1, -1, -1):
        sf[pp] = max(sf[pp + 1], aa[pp])

    bs = [0] * (nn + 1)

    for rr in range(1, nn):
        bs[rr] = pr[rr] + max(0, sf[rr] - mn[rr])

    bs[nn] = ss

    lo = 0
    hi = ((hh + ss - 1) // ss) * lm

    while lo < hi:
        md = (lo + hi) // 2
        qq, rr = divmod(md, lm)
        rr = min(rr, nn)

        if qq * ss + bs[rr] >= hh:
            hi = md
        else:
            lo = md + 1

    out.append(str(lo))

print("\n".join(out))