from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Find start: node with outdegree - indegree == 1
        start = pairs[0][0]
        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Hierholzer's algorithm (iterative)
        path = []
        stack = [start]

        while stack:
            node = stack[-1]
            if graph[node]:
                nxt = graph[node].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())

        path.reverse()

        # Convert node path to edge list
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]