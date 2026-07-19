#
# @lc app=leetcode.cn id=435 lang=python3
#
# [435] 无重叠区间
#

# @lc code=start
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        if n <= 1:
            return 0
        intervals.sort(key=lambda x: x[1])

        count = 1
        end = intervals[0][1]
        for i in range(1, n):
            if end <= intervals[i][0]:
                end = intervals[i][1]
                count += 1
        return n - count



# @lc code=end
