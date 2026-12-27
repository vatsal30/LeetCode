class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        uniq = set(nums)
        ans = 0
        for num in uniq:
            if num - 1 in uniq:
                continue
            max_cnt = 1
            while num + 1 in uniq:
                num += 1
                max_cnt += 1
            ans = max(max_cnt, ans)
        return ans