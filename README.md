# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/adhiejoey/makefun-road-networks-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/adhiejoey/makefun-road-networks-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Measured proof: on generated tests totalling ~80,000 roads (32 maps of
N=5000, M=2500, and 4 maps of N=5000, M=20000; weights 0..10^6, 10 hubs
each), the full run including interpreter startup took ~120-150 ms
(best-of-5, shared-CPU box) against the 0.75 s per-test limit. The sample
map yields `5 11`, and 300 random small graphs match a Bellman-Ford
reference exactly, including zero-weight edges, duplicate hubs, self
loops, and unreachable nodes.

How: one bulk `map(int, data.split())` parse, adjacency as lists of
`(v, w)` tuples (self loops dropped, they can never shorten a path),
then a single multi-source Dijkstra (`heapq`) seeded with all hubs at
distance 0. Reachable count and distance sum are accumulated as nodes
are settled, so there is no final scan. Python standard library only.

## Run it

```sh
python3 main.py < input.txt
```

If `/input/*.in` files exist, each is solved and written to
`/output/<id>.out`; otherwise stdin is read and answers go to stdout,
one `<reachable_count> <sum_of_distances>` line per map. MIT licensed.
