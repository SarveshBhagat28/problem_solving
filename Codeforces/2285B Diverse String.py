t = int(input())
answers = []

for _ in range(t):
    n, k = map(int, input().split())
    s = input().strip()

    ones = s.count("1")
    zeros = n - ones

    minority = max(0, min(ones, zeros) - k)
    majority = n - minority

    result = (
        1
        + majority * (majority + 1) // 2
        + minority * (minority + 1) // 2
    )

    answers.append(str(result))

print("\n".join(answers))