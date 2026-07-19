#
# @lc app=leetcode.cn id=452 lang=python3
#
# [452] 用最少数量的箭引爆气球
#

# @lc code=start
class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        n = len(points)
        if n == 0:
            return 0
        points.sort(key = lambda x: x[0])
        res = 1
        for i in range(1, n):
            if points[i - 1][1] < points[i][0]:
                res += 1
            else:
                points[i][1] = min(points[i - 1][1], points[i][1])
        return res
# @lc code=end

