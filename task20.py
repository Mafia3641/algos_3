import sys


def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    S = int(data)
    
    if S > 81:
        print(0)
        return
    
    # ways[d][s] - количество последовательностей из d цифр с суммой s
    max_d = 9
    max_sum = 81
    ways = [[0] * (max_sum + 1) for _ in range(max_d + 1)]
    ways[0][0] = 1
    
    for d in range(1, max_d + 1):
        for s in range(max_sum + 1):
            total = 0
            for digit in range(10):
                if s >= digit:
                    total += ways[d - 1][s - digit]
            ways[d][s] = total
    
    # Суммируем количество d-значных чисел (без ведущих нулей) с суммой S
    total_count = 0
    for d in range(1, max_d + 1):
        count = ways[d][S] - ways[d - 1][S]
        total_count += count
    
    if S == 1:
        total_count += 1
    
    print(total_count)

if __name__ == "__main__":
    main()