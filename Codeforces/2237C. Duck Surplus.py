tt = int(input())
rs = []

for ii in range(tt):
    nn = int(input())
    aa = map(int, input().split())

    mx = 0

    for vv in aa:
        if vv < mx:
            mx += vv
        else:
            mx = vv

    rs.append(str(mx))

print("\n".join(rs))