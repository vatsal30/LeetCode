class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        ans = 0
        while left < right:
            
            if height[left] > height[right]:
                curr_height = height[right] * (right - left)
                ans = max(ans, curr_height)
                right -= 1
            else:
                curr_height = height[left] * (right - left)
                ans = max(ans, curr_height)
                left += 1
        return ans