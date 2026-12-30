from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        preSum = []
        total = 0
        for num in nums:
            total += num
            preSum.append(total)
        
        ans = 0
        prev_sums = defaultdict(int)
        for i, num in enumerate(nums):
            curr_sum = preSum[i]
            if curr_sum == k:
                ans += 1
            diff = curr_sum - k
            if diff in prev_sums:
                ans += prev_sums[diff]
            prev_sums[curr_sum] += 1
        return ans
        