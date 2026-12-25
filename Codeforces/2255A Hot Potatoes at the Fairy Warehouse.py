tt = int(input())
out = []

for _ in range(tt):
    nn, kk = map(int, input().split())
    st = input().strip()
    ln = 2 * nn
    rs = list(st)

    for ii in range(ln):
        jj = (ii + 1) % ln

        if st[ii] == "1" and st[jj] == "0":
            rs[ii] = "0"
            rs[jj] = "1"

    sc = sum(rs[ii] == "1" for ii in range(1, ln, 2))
    out.append(str(sc) + " " + str(rs.count("1") - sc))

print("\n".join(out))