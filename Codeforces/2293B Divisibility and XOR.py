import sys

def main():
    def tokens():
        for line in sys.stdin:
            for tok in line.split():
                yield tok

    it = tokens()
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        k = int(next(it))
        if k > n + 1:
            out.append("NO")
        else:
            seq = [1]
            for s in range(n):
                seq.append(3 << s)
            out.append("YES")
            out.append(str(len(seq)))
            out.append(" ".join(map(str, seq)))
    sys.stdout.write("\n".join(out) + "\n")

main()