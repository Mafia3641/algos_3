def main():
    import sys

    data = sys.stdin.read().strip().split()
    if not data:
        return

    L = int(data[0])
    N = int(data[1])
    points = list(map(int, data[2:]))

    if N == 0:
        print(0)
        return

    points.sort()

    count = 0
    i = 0
    while i < N:
        count += 1
        start = points[i]
        # максимальная координата в текущей группе не должна превышать start + 2L
        while i < N and points[i] <= start + 2 * L:
            i += 1

    print(count)


if __name__ == "__main__":
    main()