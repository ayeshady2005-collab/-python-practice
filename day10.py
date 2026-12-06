
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]

        for node in graph:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        result = []

        def dfs(node):
            while graph[node]:
                nei = graph[node].pop()
                dfs(nei)

            result.append(node)

        dfs(start)

        result.reverse()

        ans = []

        for i in range(len(result) - 1):
            ans.append([result[i], result[i + 1]])

        return ans
