tt = int(input())
rs = []

for _ in range(tt):
    xx = int(input())
    yy = 10 ** len(str(xx)) + 1
    rs.append(str(yy))

print("\n".join(rs))