tc = int(input())
out = []

for _ in range(tc):
    num, req = map(int, input().split())
    arr = list(map(int, input().split()))

    grp = []
    cur = 1

    for pos in range(1, num):
        if arr[pos] == arr[pos - 1]:
            cur += 1
        else:
            grp.append(cur)
            cur = 1

    grp.append(cur)

    freq = [0] * (num + 1)
    tot = 0
    cnt = len(grp)

    for val in grp:
        freq[val] += 1
        tot += val

    ans = 0

    for val in range(1, num + 1):
        if freq[val] == 0:
            continue

        dif = req - tot

        if dif % cnt == 0 and dif // cnt >= 1 - val:
            ans += 1

        tot -= freq[val] * val
        cnt -= freq[val]

    out.append(str(ans))

print("\n".join(out))