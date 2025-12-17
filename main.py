import collections
deque = collections.deque

def read(name):
    try:
        with open(name, "r") as f:
            n, m = map(int, f.readline().split())
            graph = [[] for _ in range(n)]
            for _ in range(m):
                u, v = map(int, f.readline().split())
                graph[u].append(v)
                graph[v].append(u)
            start = int(f.readline().strip())
        return graph, start
    except Exception as e:
        print(f"Ошибка чтения файла: {e}")
        return [], 0

def bfs(graph, start):
    l = len(graph)
    visited = [False] * l
    order = []
    visited[start] = True
    queue = deque([start])


    while queue:
        v = queue.popleft()
        order.append(v)
        for neighbor in graph[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
    return order


def write(name, order):
    with open(name, 'w') as f:
        f.write(' '.join(map(str, order)))

def main():
    input_file = 'input.txt'
    output_bfs_file = 'output_bfs.txt'

    graph, start = read(input_file)
    if not graph:
        print("пустая строка или ошибка ввода")
        return

    if start < 0 or start >= len(graph):
        print("Стартовая вершина вне диапазона")
        return

    bfs_order = bfs(graph, start)
    write(output_bfs_file, bfs_order)

    print("BFS порядок обхода:", bfs_order)
if __name__ == "__main__":
    main()
