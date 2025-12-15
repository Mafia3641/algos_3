import sys
from collections import deque


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    it = iter(data)
    N = int(next(it))
    
    graph = [[] for _ in range(N)]
    
    # Считываем списки друзей
    for i in range(N):
        while True:
            value = int(next(it))
            if value == 0:
                break
            j = value - 1
            if j not in graph[i]:
                graph[i].append(j)
            if i not in graph[j]:
                graph[j].append(i)
    
    for i in range(N):
        if not graph[i]:
            print(0)
            return
    
    visited = [False] * N
    color = [-1] * N
    
    for start in range(N):
        if not visited[start]:
            queue = deque([start])
            visited[start] = True
            color[start] = 0
            
            while queue:
                u = queue.popleft()
                for v in graph[u]:
                    if not visited[v]:
                        visited[v] = True
                        color[v] = 1 - color[u]
                        queue.append(v)
    
    team0 = [i+1 for i in range(N) if color[i] == 0]
    
    print(len(team0))
    if team0:
        print(' '.join(map(str, team0)))

if __name__ == "__main__":
    main()