from collections import defaultdict, Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ls, lt = len(s), len(t)
        if lt > ls:
            return ""
        cs, ct = defaultdict(int), Counter(t)
        have, needed = 0, len(ct)
        left = 0
        ans = (0, float("inf"))
        for right in range(ls):
            rc = s[right]
            cs[rc] += 1
            if rc in ct and ct[rc] == cs[rc]:
                have += 1
            
            while have == needed:
                if (ans[1] - ans[0]) > (right - left):
                    ans = (left, right)
                lc = s[left]
                cs[lc] -= 1
                if lc in ct and cs[lc] < ct[lc]:
                    have -= 1
                left += 1
        return s[ans[0]: ans[1] + 1] if ans[1] != float("inf") else ""