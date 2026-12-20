tt = int(input())
oo = []

for _ in range(tt):
    xx, yy = map(int, input().split())
    dd = abs(xx - yy)

    if dd == 0:
        an = 1
    else:
        an = 0
        dv = 1

        while dv * dv <= dd:
            if dd % dv == 0:
                an += 1
                if dv * dv != dd:
                    an += 1
            dv += 1

    ar = ["1"] * xx + ["-1"] * yy

    oo.append(str(an))
    oo.append(" ".join(ar))

print("\n".join(oo))