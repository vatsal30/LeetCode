class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans, left = 0, 0
        visited = {}
        for right in range(len(s)):
            visited[s[right]] = visited.get(s[right], 0) + 1
            while visited[s[right]] > 1:
                visited[s[left]] -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans