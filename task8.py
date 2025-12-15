import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    
    it = iter(data)
    N = int(next(it))

    total_B = 0
    C = []
    # Находим наиболее выгодные столбцы (для разницы в очках)
    for _ in range(N):
        A = int(next(it))
        B = int(next(it))
        total_B += B
        C.append(A + B)
    
    C.sort(reverse=True)
    # Берем наиболее выгодный столбец, чтобы максимизировать
    # разницу в очках в будущем.
    sum_first_C = sum(C[i] for i in range(0, N, 2))
    result = sum_first_C - total_B

    sys.stdout.write(str(result))

if __name__ == "__main__":
    solve()