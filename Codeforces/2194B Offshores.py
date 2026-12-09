tt = int(input())
oo = []

for jj in range(tt):
    nn, xx, yy = map(int, input().split())
    aa = list(map(int, input().split()))

    sm = sum(zz // xx for zz in aa)
    ans = max(
        zz + (sm - aa[ii] // xx) * yy
        for ii, zz in enumerate(aa)
    )

    oo.append(str(ans))

print("\n".join(oo))