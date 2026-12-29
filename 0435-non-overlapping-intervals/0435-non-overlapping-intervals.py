class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        ans = 0
        intervals.sort()
        last = -1
        for i, (start, end) in enumerate(intervals):
            if last == -1:
                last = 0
                continue
            if intervals[last][1] > start:
                if intervals[last][1] > end:
                    last = i
                ans += 1
            else:
                # print(start, end)
                last = i
        return ans