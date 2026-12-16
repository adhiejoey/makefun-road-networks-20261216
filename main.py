#!/usr/bin/env python3
"""Road Networks: multi-source Dijkstra, fastest Python.

Every hub starts at distance 0 in one heap, so a whole map costs a
single Dijkstra pass instead of one per hub. Standard library only.
"""
import sys
from heapq import heappop, heappush

INF = 1 << 62  # larger than any real shortest path in the inputs


def solve(data):
    """data: bytes -> bytes. One multi-source Dijkstra per map.

    Output per map: the farthest node's distance from its nearest hub.
    """
    if not data:
        return b""
    a = list(map(int, data.split()))
    if not a:
        return b""
    t = a[0]
    p = 1
    out = []
    append = out.append
    for _ in range(t):
        n = a[p]
        m = a[p + 1]
        s = a[p + 2]
        p += 3
        hubs = a[p:p + s]
        p += s
        adj = [[] for _ in range(n)]
        it = iter(a[p:p + 3 * m])
        p += 3 * m
        for u, v, w in zip(it, it, it):
            if u != v:  # self loops can never shorten a path (w >= 0)
                adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:  # also deduplicates repeated hubs
                dist[h] = 0
                heap.append((0, h))
        # heap of (0, h) entries is already a valid heap
        reachable = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            reachable += 1
            total += d
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        append("%d %d" % (reachable, total))
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        from os import listdir, makedirs
        names = [x for x in listdir("/input") if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        makedirs("/output", exist_ok=True)
        for name in sorted(names):
            with open("/input/" + name, "rb") as f:
                result = solve(f.read())
            with open("/output/" + name[:-3] + ".out", "wb") as f:
                f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
