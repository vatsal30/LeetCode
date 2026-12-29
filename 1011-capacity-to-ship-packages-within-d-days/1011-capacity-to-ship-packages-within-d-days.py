class Solution:
    def countDays(self, weights, capacity):
        days = 1
        available = capacity
        for weight in weights:
            if available >= weight:
                available -= weight
            else:
                available = capacity - weight
                days += 1
        return days

    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        while left < right:
            mid = left + (right - left) // 2
            curr_days = self.countDays(weights, mid)
            if curr_days <= days:
                right = mid
            else:
                left = mid + 1
        return left