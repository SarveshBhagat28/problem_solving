tt = int(input())
out = []

for _ in range(tt):
    nn, xx, ss = map(int, input().split())
    st = input().strip()

    dp = [-1] * (xx + 1)
    dp[0] = 0

    for ch in st:
        for qt in range(xx, -1, -1):
            ps = dp[qt]

            if ps < 0:
                continue

            if ch == "I":
                if qt < xx:
                    dp[qt + 1] = max(dp[qt + 1], ps + 1)

            elif ch == "E":
                if qt > 0 and ps < qt * ss:
                    dp[qt] = ps + 1

            else:
                if qt > 0 and ps < qt * ss:
                    dp[qt] = max(dp[qt], ps + 1)

                if qt < xx:
                    dp[qt + 1] = max(dp[qt + 1], ps + 1)

    out.append(str(max(dp)))

print("\n".join(out))