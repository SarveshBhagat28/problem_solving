def push(heap, value):
    heap.append(value)
    i = len(heap) - 1

    while i:
        p = (i - 1) // 2

        if heap[p] >= value:
            break

        heap[i] = heap[p]
        i = p

    heap[i] = value


def pop_max(heap):
    result = heap[0]
    last = heap.pop()

    if heap:
        i = 0

        while True:
            left = i * 2 + 1

            if left >= len(heap):
                break

            right = left + 1
            child = left

            if right < len(heap) and heap[right] > heap[left]:
                child = right

            if heap[child] <= last:
                break

            heap[i] = heap[child]
            i = child

        heap[i] = last

    return result


def values():
    while True:
        try:
            for value in input().split():
                yield int(value)
        except EOFError:
            return


it = values()
t = next(it)
answers = []

for _ in range(t):
    n = next(it)
    m = next(it)
    a = [next(it) for _ in range(n)]

    k = m - 1
    heap = []
    total = 0

    for i in range(k):
        push(heap, a[i])
        total += a[i]

    best = None

    for j in range(k, n):
        score = m * a[j] - total

        if best is None or score > best:
            best = score

        if j + 1 < n and k:
            push(heap, a[j])
            total += a[j]

            if len(heap) > k:
                total -= pop_max(heap)

    answers.append(str(best))

print("\n".join(answers))