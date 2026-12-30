nn, mm = map(int, input().split())
mp = {}

for _ in range(mm):
    aa, bb = input().split()
    mp[aa] = aa if len(aa) <= len(bb) else bb

cc = input().split()
print(*[mp[vv] for vv in cc])