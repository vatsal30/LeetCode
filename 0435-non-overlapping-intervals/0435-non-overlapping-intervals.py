class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        kept = 0
        prev_end = float("-inf")
        for start, end in sorted(intervals, key = lambda x: x[1]):
            if start >= prev_end:
                kept += 1
                prev_end = end

        return len(intervals) - kept