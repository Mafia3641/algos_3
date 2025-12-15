def main():
    import sys

    data = sys.stdin.read().strip().split()
    if not data:
        return

    N = int(data[0])
    rates = []
    idx = 1
    for _ in range(N):
        rd = float(data[idx])
        re = float(data[idx + 1])
        rates.append((rd, re))
        idx += 2

    bestR = 100.0
    bestD = 0.0
    bestE = 0.0

    for rd, re in rates:
        newR = max(bestR, bestD * rd, bestE * re)
        newD = max(bestR / rd, bestD, bestE * re / rd)
        newE = max(bestR / re, bestD * rd / re, bestE)

        bestR, bestD, bestE = newR, newD, newE

    print(f"{bestR:.2f}")

if __name__ == "__main__":
    main()