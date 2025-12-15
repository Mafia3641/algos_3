import sys

def main():
    """
    Находит вес максимального остовного дерева в неориентированном графе.
    Если граф несвязный, выводит "Oops! I did it again".
    """
    data = sys.stdin.read().strip().split()
    if not data:
        return

    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    edges = []
    for _ in range(m):
        u = int(next(it)) - 1  # переход к 0-индексации
        v = int(next(it)) - 1
        w = int(next(it))
        edges.append((w, u, v))

    # Сортируем рёбра по убыванию веса для построения максимального остова
    edges.sort(reverse=True, key=lambda x: x[0])

    # Система непересекающихся множеств (DSU)
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        # Сжатие пути
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        # Объединение по рангу
        if rank[rx] < rank[ry]:
            parent[rx] = ry
        elif rank[rx] > rank[ry]:
            parent[ry] = rx
        else:
            parent[ry] = rx
            rank[rx] += 1
        return True

    total_weight = 0
    edges_used = 0

    for w, u, v in edges:
        if union(u, v):
            total_weight += w
            edges_used += 1
            if edges_used == n - 1:
                break

    # Остовное дерево существует, если использовано n-1 ребро
    if edges_used == n - 1:
        print(total_weight)
    else:
        print("Oops! I did it again")

if __name__ == "__main__":
    main()