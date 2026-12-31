from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        time = 0
        DIRECTIONS = [(1, 0), (-1,  0), (0, 1), (0, -1)]
        rootens = set()
        fresh = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    rootens.add((r,c))
                elif grid[r][c] == 1:
                    fresh.add((r, c))

        while rootens:
            new = set()
            for r, c in rootens:
                for dx, dy in DIRECTIONS:
                    x, y = r + dx, c + dy
                    if (x, y) in fresh:
                        fresh.remove((x, y))
                        new.add((x, y))
            if new:
                time += 1
            rootens = new
        return time if len(fresh) == 0 else -1