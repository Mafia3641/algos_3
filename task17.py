import sys

def kadane(arr):
    """
    Находит максимальную сумму подотрезка в одномерном массиве.
    
    params:
    arr: список чисел
    
    returns:
    максимальная сумма подотрезка
    """
    max_current = max_global = arr[0]
    for x in arr[1:]:
        max_current = max(x, max_current + x)
        if max_current > max_global:
            max_global = max_current
    return max_global


def max_submatrix_sum(matrix, rows, cols):
    """
    Находит максимальную сумму подматрицы в матрице размером rows x cols.
    Перебираем все начала верхней границы (строка) 
    и все концы нижней границы (строки).
    
    params:
    matrix: двумерный список чисел
    rows: количество строк
    cols: количество столбцов
    
    returns:
    максимальная сумма подматрицы
    """
    max_sum = float('-inf')
    
    for top in range(rows):
        # Массив для хранения сумм столбцов
        temp = [0] * cols
        
        # Перебираем все возможные нижние границы подматрицы
        for bottom in range(top, rows):
            for c in range(cols):
                temp[c] += matrix[bottom][c]
            
            # Находим максимальную сумму в temp
            current_max = kadane(temp)
            
            if current_max > max_sum:
                max_sum = current_max
    
    return max_sum


def main():
    """
    Основная функция. Считывает матрицу, находит максимальную сумму подматрицы.
    Транскрибирует в случае если M>N.
    """
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    it = iter(data)
    N = int(next(it))
    M = int(next(it))
    
    matrix = [[int(next(it)) for _ in range(M)] for _ in range(N)]
    
    if N <= M:
        max_sum = max_submatrix_sum(matrix, N, M)
    else:
        # Транспонируем матрицу для оптимизации
        transposed = [[0] * N for _ in range(M)]
        for i in range(N):
            for j in range(M):
                transposed[j][i] = matrix[i][j]
        max_sum = max_submatrix_sum(transposed, M, N)
    
    print(max_sum)


if __name__ == "__main__":
    main()