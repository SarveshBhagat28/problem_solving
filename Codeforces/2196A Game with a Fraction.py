tt = int(input())
rs = []

for _ in range(tt):
    pp, qq = map(int, input().split())

    if pp < qq and 3 * pp >= 2 * qq:
        rs.append("Bob")
    else:
        rs.append("Alice")

print("\n".join(rs))