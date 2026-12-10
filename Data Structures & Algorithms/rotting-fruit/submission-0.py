class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        visit = set()
        fresh = [0]

        def addmore(r,c):
            if (r<0 or c<0 or c== cols or r==rows or (r,c) in visit or 
                grid[r][c] != 1):
                return
            grid[r][c] = 2     
            fresh[0] -= 1           
            q.append((r,c))
            visit.add((r,c))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                    visit.add((r,c))
                if grid[r][c] == 1:
                    fresh[0] += 1
        
        time = 0
        while q and fresh[0]>0:
            for i in range(len(q)):
                r,c = q.popleft()            
                addmore(r+1,c)
                addmore(r-1,c)
                addmore(r,c+1)
                addmore(r,c-1)
            time+=1
                
        return time if fresh[0] == 0 else -1


