#
# @lc app=leetcode.cn id=56 lang=python3
#
# [56] 合并区间
#

# @lc code=start
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        n = len(intervals)
        if n == 0:
            return []
        intervals.sort(key=lambda x: x[0])
        end = intervals[0][1]
        last = intervals[0][0]
        res = []
        for i in range(1, n):
            if intervals[i][0] > end:
                res.append([last, end])
                last = intervals[i][0]
            end = max(intervals[i][1], end)
        res.append([last, end])
        return res


# @lc code=end
