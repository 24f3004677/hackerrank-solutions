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

        ptr  = defaultdict(int)   # ptr[node] = next unused edge index
        path = []
        stack = [start]

        while stack:
            node = stack[-1]
            if ptr[node] < len(graph[node]):
                nxt = graph[node][ptr[node]]
                ptr[node] += 1
                stack.append(nxt)
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]