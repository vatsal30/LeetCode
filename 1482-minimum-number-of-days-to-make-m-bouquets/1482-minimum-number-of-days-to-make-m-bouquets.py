class Solution:
    def countDays(self, bloomDay, k, day):
        adj = 0
        bouquets = 0
        for d in bloomDay:
            if d <= day:
                adj += 1
            else:
                adj = 0
            if adj == k:
                bouquets += 1
                adj = 0
        return bouquets

    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n = len(bloomDay)
        if n < m * k:
            return -1
        left, right = min(bloomDay), max(bloomDay)
        while left < right:
            mid = left + (right - left) // 2
            bouquets = self.countDays(bloomDay, k, mid)
            if bouquets >= m:
                right = mid
            else:
                left = mid + 1
        return left