t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    cnt0 = a.count(0)

    if cnt0 == 1:
        print("NO")
    else:
        print("YES")
        if cnt0 == 0:
            print("A" * n)
        else:
            ans = []
            used = 0
            for x in a:
                if x == 0:
                    if used == 0:
                        ans.append('A')
                        used = 1
                    elif used == 1:
                        ans.append('B')
                        used = 2
                    else:
                        ans.append('A')
                else:
                    ans.append('C')
            print("".join(ans))