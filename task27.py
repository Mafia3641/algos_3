import sys
import math


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    n = int(data[0])
    coords = []
    idx = 1
    for i in range(n):
        x = float(data[idx])
        y = float(data[idx + 1])
        coords.append((x, y))
        idx += 2
    
    INF = float('inf')
    used = [False] * n
    min_edge = [INF] * n
    min_edge[0] = 0
    max_edge_in_mst = 0
    
    for _ in range(n):
        # Находим вершину с минимальным расстоянием до текущего дерева
        v = -1
        for j in range(n):
            if not used[j] and (v == -1 or min_edge[j] < min_edge[v]):
                v = j
        
        used[v] = True
        if min_edge[v] > max_edge_in_mst:
            max_edge_in_mst = min_edge[v]
        
        # Обновляем минимальные расстояния до дерева для оставшихся вершин
        for to in range(n):
            if not used[to]:
                dx = coords[v][0] - coords[to][0]
                dy = coords[v][1] - coords[to][1]
                dist = math.sqrt(dx*dx + dy*dy)
                if dist < min_edge[to]:
                    min_edge[to] = dist
    
    print(f"{max_edge_in_mst:.4f}")

if __name__ == "__main__":
    main()