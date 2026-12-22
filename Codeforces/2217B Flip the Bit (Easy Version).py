tc = int(input())
out = []

for _ in range(tc):
    nn, kk = map(int, input().split())
    aa = list(map(int, input().split()))
    pp = int(input()) - 1
    xx = aa[pp]

    lf = 0
    pv = 0

    for ii in range(pp):
        cv = aa[ii] ^ xx
        if cv != pv:
            lf += 1
        pv = cv

    rt = 0
    pv = 0

    for ii in range(nn - 1, pp, -1):
        cv = aa[ii] ^ xx
        if cv != pv:
            rt += 1
        pv = cv

    an = max(lf, rt)

    if an % 2:
        an += 1

    out.append(str(an))

print("\n".join(out))