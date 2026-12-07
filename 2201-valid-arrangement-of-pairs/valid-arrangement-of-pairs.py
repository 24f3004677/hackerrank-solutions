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

        # Find a cycle from a node, returning it as a node sequence
        def find_cycle(node):
            cycle, cur = [], node
            while graph[cur]:
                cycle.append(cur)
                cur = graph[cur].pop()
            cycle.append(cur)           # close the loop
            return cycle

        # Build initial cycle
        path = find_cycle(start)

        # Keep splicing cycles in at any node with unused edges
        i = 0
        while i < len(path):
            if graph[path[i]]:
                new_cycle = find_cycle(path[i])
                # path[i] appears at end of new_cycle too; splice
                path = path[:i] + new_cycle[:-1] + path[i:]
            else:
                i += 1

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]