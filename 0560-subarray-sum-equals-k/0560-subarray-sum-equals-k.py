from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total = ans = 0
        seen = defaultdict(int)
        seen[0] = 1
        for num in nums:
            total += num
            ans += seen.get(total - k, 0)
            seen[total] += 1
        return ans
        