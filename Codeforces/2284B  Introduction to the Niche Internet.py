tt = int(input())
out = []

for ii in range(tt):
    nn, kk = map(int, input().split())
    aa = sorted(map(int, input().split()))

    mx = aa[-1]
    rrrct = aa.count(mx)

    if ct > kk:
        out.append("NO")
    else:
        lo = aa[:nn - kk][::-1]
        hi = aa[nn - kk:]
        out.append("YES")
        out.append(" ".join(map(str, hi + lo)))

print("\n".join(out))