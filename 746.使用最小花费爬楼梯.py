#
# @lc app=leetcode.cn id=746 lang=python3
#
# [746] 使用最小花费爬楼梯
#

# @lc code=start
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        length = len(cost)
        if length <= 1:
            return 0
        a, b = 0, 0
        for i in range(2, length + 1):
            a, b = b, min(a + cost[i - 2], b + cost[i - 1])
        return b


# @lc code=end
