
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Give every ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        itemGraph = defaultdict(list)
        groupGraph = defaultdict(list)

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        # Build both graphs
        for i in range(n):
            for prev in beforeItems[i]:

                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == size:
                return result

            return []

        # Sort groups
        sortedGroups = topoSort(
            groupGraph, groupIndegree, m
        )

        if not sortedGroups:
            return []

        # Sort items
        sortedItems = topoSort(
            itemGraph, itemIndegree, n
        )

        if not sortedItems:
            return []

        # Collect items by group
        groupItems = defaultdict(list)

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Construct final answer
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer
