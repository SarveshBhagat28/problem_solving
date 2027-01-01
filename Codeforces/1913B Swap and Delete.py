tt = int(input())
oo = []

for _ in range(tt):
    ss = input().strip()
    nn = len(ss)
    zc = ss.count("0")
    oc = nn - zc
    zz = 0
    oo2 = 0
    ln = 0

    for ch in ss:
        if ch == "0":
            zz += 1
        else:
            oo2 += 1

        if zz > oc or oo2 > zc:
            break

        ln += 1

    oo.append(str(nn - ln))

print("\n".join(oo))
