class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        m, n = len(heights), len(heights[0])
        DIRECTIONS = [(1,0), (-1, 0), (0, 1), (0, -1)]
        
        def reach(starts):
            seen = set(starts)
            points = list(starts)
            while points:
                r, c = points.pop()
                for dx, dy in DIRECTIONS:
                    x, y = r + dx, c + dy
                    if 0 <= x < m and 0 <= y < n and (x, y) not in seen and heights[x][y] >= heights[r][c]:
                        seen.add((x, y))
                        points.append((x, y))
            return seen
        
       
        pacific = reach({(r, 0) for r in range(m)} | {(0, c) for c in range(n)})
        atlantic = reach({(r, n-1) for r in range(m)} | {(m-1, c) for c in range(n)})
        
        return [(r, c) for r,c in pacific & atlantic]