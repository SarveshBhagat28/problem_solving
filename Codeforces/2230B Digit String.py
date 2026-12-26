tt = int(input())
out = []

for _ in range(tt):
    st = input().strip()
    n = len(st)

    sf = sum(ch in "13" for ch in st)
    p2 = 0
    bst = sf

    for ch in st:
        if ch in "13":
            sf -= 1
        elif ch == "2":
            p2 += 1

        bst = max(bst, p2 + sf)

    out.append(str(n - bst))

print("\n".join(out))