class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        

        adj = {i:[] for i in range(n)}
        visit = set()

        for n1,n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        def dfs(i):
            visit.add(i)
            for j in adj[i]:
                if j not in visit:
                    dfs(j)

        count = 0
        for i in range(n):
            if i not in visit:
                dfs(i)
                count+=1
        return count