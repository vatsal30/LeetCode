class Solution:
    
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def dfs(r, c, vis):
            if  not (0 <= r < len(grid) and 0 <= c < len(grid[0])) or grid[r][c] == "0":
                return 
            for dx, dy in DIRECTIONS:
                x = r + dx
                y = c + dy
                if (x, y) not in vis:
                    vis.add((x, y))
                    dfs(x, y, vis)
            
        vis = set()
        cnt = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in vis:
                    cnt += 1
                    dfs(r, c, vis)
        return cnt