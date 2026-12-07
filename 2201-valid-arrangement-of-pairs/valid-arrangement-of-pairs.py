import sys
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        sys.setrecursionlimit(300000)  # E can be 1e5

        graph  = defaultdict(list)
        indeg  = defaultdict(int)
        outdeg = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdeg[u] += 1
            indeg[v]  += 1

        start = pairs[0][0]
        for node in outdeg:
            if outdeg[node] - indeg[node] == 1:
                start = node
                break

        path = []
        def dfs(node):
            while graph[node]:
                dfs(graph[node].pop())
            path.append(node)          # append on the way out

        dfs(start)
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]