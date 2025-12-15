import math


def distance(p1, p2):
    """Расстояние между двумя точками."""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def main():
    v_walk, v_subway = map(float, input().split())
    N = int(input())
    stations = []
    for _ in range(N):
        x, y = map(float, input().split())
        stations.append((x, y))

    connections = []
    while True:
        a, b = map(int, input().split())
        if a == 0 and b == 0:
            break
        connections.append((a, b))

    A = tuple(map(float, input().split()))
    B = tuple(map(float, input().split()))

    points = [A] + stations + [B]
    V = N + 2 # Включаем точки А и В

    # Пешком
    time = [[0.0] * V for _ in range(V)]
    # Строим матрицу времени
    for i in range(V):
        for j in range(i + 1, V):
            d = distance(points[i], points[j])
            t = d / v_walk
            time[i][j] = t
            time[j][i] = t

    # Метро
    for a, b in connections:
        d = distance(points[a], points[b])
        t = d / v_subway
        if t < time[a][b]:
            time[a][b] = t
            time[b][a] = t

    INF = 1e100
    dist = [INF] * V # Минимальное время до каждой вершины
    dist[0] = 0.0
    visited = [False] * V
    prev = [-1] * V # Предыдущая вершина в кратчайшем пути

    for _ in range(V):
        u = -1
        min_dist = INF
        for i in range(V):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i
        if u == -1:
            break
        visited[u] = True

        for v in range(V):
            if not visited[v] and dist[u] + time[u][v] < dist[v]:
                dist[v] = dist[u] + time[u][v]
                prev[v] = u

    # Теперь идем обратно от В к А, восстанавливая путь
    path = []
    cur = V - 1
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    # После чего переворачиваем цепочку перемещений
    path.reverse()

    station_path = [node for node in path if 1 <= node <= N]
    print("{:.7f}".format(dist[V - 1]))

    if not station_path:
        print(0)
    else:
        print(len(station_path), end='')
        for station in station_path:
            print(' {}'.format(station), end='')
        print()

if __name__ == "__main__":
    main()

1 100
4
0 0
1 0
9 0
9 9
1 2
1 3
2 4
0 0
10 10
10 0