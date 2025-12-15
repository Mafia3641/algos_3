import sys


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return

    n = int(data[0])
    if n == 0:
        print("True")
        return

    points = list(map(int, data[1:1 + n]))
    total = sum(points)

    if total % 2 == 1:
        print("False")
        return

    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True  # нулевую сумму всегда можно набрать

    for x in points:
        # Обходим массив с конца
        for i in range(target, x - 1, -1):
            if dp[i - x]:
                dp[i] = True

        if dp[target]:
            print("True")
            return

    print("False")

if __name__ == "__main__":
    main()
    