from collections import defaultdict, deque

class Solution:
    def validArrangement(self, pairs):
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

        path  = deque()
        stack = [start]
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.appendleft(stack.pop())

        path = list(path)
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]