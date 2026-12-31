class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        
        m, n = len(heights), len(heights[0])
        reachable = [[[] for _ in range(n)] for _ in range(m)]
        DIRECTIONS = [(1,0), (-1, 0), (0, 1), (0, -1)]
        def dfs(r, c, vis):
            if (r, c) in vis:
                return
            
            reachable[r][c].append(1)
            vis.add((r, c))
            for dx, dy in DIRECTIONS:
                x, y = r + dx, c + dy
                if 0 <= x < m and 0 <= y < n and heights[x][y] >= heights[r][c]:
                    dfs(x, y, vis)
        
        vis = set() 
        # Pacific
        for r in range(m):
            dfs(r, 0, vis)
        
        for c in range(n):
            dfs(0, c, vis)
        
        vis = set() 
        # Atlantic
        for r in range(m):
            dfs(r, n-1, vis)
        
        for c in range(n):
            dfs(m-1, c, vis)

        ans = []
        for r in range(m):
            for c in range(n):
                if len(reachable[r][c]) == 2:
                    ans.append([r, c])
        return ans