"""MST Blitz: Kruskal with path compression; prints MST weight or -1."""

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 2:
        return
    n = data[0]
    if n <= 1:
        print(0)
        return
    edges = [(data[i + 2], data[i], data[i + 1]) for i in range(2, len(data) - 2, 3)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    taken = 0
    for w, u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            continue
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            break
    print(total if taken == n - 1 else -1)


if __name__ == "__main__":
    main()
