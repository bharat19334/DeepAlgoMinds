class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        groupGraph = [[] for i in range(m)]
        itemGraph = [[] for i in range(n)]

        groupIn = [0] * m
        itemIn = [0] * n

        for i in range(n):
            for j in beforeItems[i]:

                itemGraph[j].append(i)
                itemIn[i] += 1

                if group[i] != group[j]:
                    groupGraph[group[j]].append(group[i])
                    groupIn[group[i]] += 1

        def topo(graph, indegree):
            q = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            ans = []

            while q:
                node = q.pop(0)
                ans.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(ans) == len(indegree):
                return ans

            return []

        groupOrder = topo(groupGraph, groupIn)
        itemOrder = topo(itemGraph, itemIn)

        if not groupOrder or not itemOrder:
            return []

        groupItems = [[] for i in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        ans = []

        for g in groupOrder:
            ans.extend(groupItems[g])

        return ans
        