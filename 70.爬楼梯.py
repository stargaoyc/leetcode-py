#
# @lc app=leetcode.cn id=70 lang=python3
#
# [70] 爬楼梯
#

# @lc code=start
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return n
        n1, n2 = 1, 2
        for _ in range(2, n):
            n1, n2 = n2, n1 + n2
        return n2


# @lc code=end
