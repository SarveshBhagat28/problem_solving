def f(x):
    return sum(int(d) ** 2 for d in str(x))

cycle = [4, 16, 37, 58, 89, 145, 42, 20]
pos = {x: i for i, x in enumerate(cycle)}

t = int(input())

for _ in range(t):
    n = int(input())
    a = []

    while len(a) < n:
        a += map(int, input().split())

    cnt = [0] * 9
    ans = 0

    for x in a:
        steps = 0

        while x != 1 and x not in pos:
            x = f(x)
            steps += 1

        key = 0 if x == 1 else (pos[x] - steps) % 8 + 1
        ans += cnt[key]
        cnt[key] += 1

    print(ans)